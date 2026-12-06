import Foundation
import AppKit
import CoreText
import ImageIO

let args=CommandLine.arguments
if args.count<3 {fatalError("Usage: swift render_pdf.swift document.json output.pdf")}
let data=try Data(contentsOf:URL(fileURLWithPath:args[1]))
let doc=try JSONSerialization.jsonObject(with:data) as! [String:Any]
var media=CGRect(x:0,y:0,width:595.28,height:841.89)
let pdf=CGContext(URL(fileURLWithPath:args[2]) as CFURL,mediaBox:&media,[kCGPDFContextTitle:doc["title"] as? String ?? "TSIS #01",kCGPDFContextAuthor:"Sayak Yedige"] as CFDictionary)!
let W=media.width,H=media.height,margin:CGFloat=48,usable:CGFloat=499.28
let ink=NSColor(calibratedRed:0.09,green:0.15,blue:0.14,alpha:1)
let blue=NSColor(calibratedRed:0.14,green:0.31,blue:0.87,alpha:1)
let gray=NSColor(calibratedRed:0.32,green:0.38,blue:0.36,alpha:1)
var y:CGFloat=0,page=0
func attr(_ text:String,_ size:CGFloat=10.3,_ bold:Bool=false,_ color:NSColor=ink,_ mono:Bool=false)->NSAttributedString {
 let style=NSMutableParagraphStyle();style.lineSpacing=size*0.25;style.lineBreakMode = .byWordWrapping
 let font=mono ? NSFont.monospacedSystemFont(ofSize:size,weight:.regular):NSFont.systemFont(ofSize:size,weight:bold ? .semibold:.regular)
 return NSAttributedString(string:text,attributes:[.font:font,.foregroundColor:color,.paragraphStyle:style])
}
func height(_ a:NSAttributedString,_ width:CGFloat)->CGFloat {
 let fs=CTFramesetterCreateWithAttributedString(a)
 return ceil(CTFramesetterSuggestFrameSizeWithConstraints(fs,CFRange(location:0,length:0),nil,CGSize(width:width,height:100000),nil).height)+2
}
func paint(_ a:NSAttributedString,_ x:CGFloat,_ top:CGFloat,_ width:CGFloat,_ ht:CGFloat) {
 let fs=CTFramesetterCreateWithAttributedString(a)
 let rect=CGRect(x:x,y:H-top-ht,width:width,height:ht)
 let fr=CTFramesetterCreateFrame(fs,CFRange(location:0,length:0),CGPath(rect:rect,transform:nil),nil)
 pdf.textMatrix = .identity;CTFrameDraw(fr,pdf)
}
func line(_ top:CGFloat){pdf.setStrokeColor(NSColor(calibratedWhite:0.82,alpha:1).cgColor);pdf.setLineWidth(0.5);pdf.move(to:CGPoint(x:margin,y:H-top));pdf.addLine(to:CGPoint(x:W-margin,y:H-top));pdf.strokePath()}
func startPage(){
 if page>0{pdf.endPDFPage()};pdf.beginPDFPage(nil);page+=1
 paint(attr("SOFTWARE ENGINEERING  /  TSIS #01",8,true,gray),margin,23,420,15)
 paint(attr(String(format:"%02d",page),8,true,gray),W-margin-25,H-30,30,13)
 paint(attr("SAYAK YEDIGE  ·  6 DECEMBER 2026",7,false,gray),margin,H-30,400,13)
 line(44);y=64
}
func ensure(_ ht:CGFloat){if y+ht>H-55{startPage()}}
func paragraph(_ text:String,_ size:CGFloat=10.3,_ bold:Bool=false,_ color:NSColor=ink,_ mono:Bool=false,_ space:CGFloat=10){
 var a=attr(text,size,bold,color,mono)
 while a.length>0 {
  let ht=height(a,usable)
  if ht<H-120{ensure(ht+space);paint(a,margin,y,usable,ht);y+=ht+space;return}
  if H-55-y<80{startPage()}
  let available=H-55-y
  let fs=CTFramesetterCreateWithAttributedString(a)
  let r=CGRect(x:margin,y:55,width:usable,height:available)
  let fr=CTFramesetterCreateFrame(fs,CFRange(location:0,length:0),CGPath(rect:r,transform:nil),nil)
  let range=CTFrameGetVisibleStringRange(fr);CTFrameDraw(fr,pdf)
  if range.length==0{return}
  a=a.attributedSubstring(from:NSRange(location:range.length,length:a.length-range.length));startPage()
 }
}
func table(_ headers:[String],_ rows:[[String]],_ fractions:[CGFloat]){
 let fractions=fractions.count==headers.count ? fractions:Array(repeating:1/CGFloat(headers.count),count:headers.count)
 let widths=fractions.map{$0*usable}
 func row(_ values:[String],_ head:Bool){
  let cells=values.enumerated().map{attr($0.element,head ? 8.1:8.0,head,head ? NSColor.white:ink)}
  var ht:CGFloat=26
  for (i,a) in cells.enumerated(){ht=max(ht,height(a,widths[i]-14)+14)}
  ensure(ht)
  pdf.setFillColor((head ? ink:(page%2==0 ? NSColor(calibratedWhite:0.96,alpha:1):NSColor(calibratedWhite:0.97,alpha:1))).cgColor)
  pdf.fill(CGRect(x:margin,y:H-y-ht,width:usable,height:ht))
  var x=margin
  for(i,a)in cells.enumerated(){paint(a,x+7,y+7,widths[i]-14,ht-10);x+=widths[i]}
  pdf.setStrokeColor(NSColor(calibratedWhite:0.84,alpha:1).cgColor);pdf.setLineWidth(0.35);pdf.move(to:CGPoint(x:margin,y:H-y-ht));pdf.addLine(to:CGPoint(x:W-margin,y:H-y-ht));pdf.strokePath();y+=ht
 }
 row(headers,true)
 for r in rows {if y+70>H-55{startPage();row(headers,true)};row(r,false)}
 y+=14
}
func image(_ path:String,_ caption:String,_ maxHeight:CGFloat){
 guard let src=CGImageSourceCreateWithURL(URL(fileURLWithPath:path) as CFURL,nil),let im=CGImageSourceCreateImageAtIndex(src,0,nil) else {paragraph("Image unavailable: "+path);return}
 let ratio=min(usable/CGFloat(im.width),maxHeight/CGFloat(im.height));let w=CGFloat(im.width)*ratio,h=CGFloat(im.height)*ratio
 ensure(h+40);pdf.setFillColor(NSColor(calibratedWhite:0.94,alpha:1).cgColor);pdf.fill(CGRect(x:margin,y:H-y-h,width:usable,height:h))
 pdf.draw(im,in:CGRect(x:margin+(usable-w)/2,y:H-y-h,width:w,height:h));y+=h+8
 paragraph(caption,8,false,gray,false,14)
}
func wireframe(_ mobile:Bool){
 let ht:CGFloat=mobile ? 535:390;ensure(ht+35)
 let outerW:CGFloat=mobile ? 220:usable,outerX=margin+(usable-outerW)/2
 pdf.setStrokeColor(gray.cgColor);pdf.setLineWidth(1);pdf.stroke(CGRect(x:outerX,y:H-y-ht,width:outerW,height:ht))
 let labels=mobile ? ["WORDMARK | LANGUAGES | MENU","INTRODUCTION + ACTIONS","ORIGINAL ARTWORK","ABOUT + FACTS","EDUCATION + SUBJECTS","PROJECT FILTERS + 4 STACKED CARDS","3 STACKED HOBBIES","FUTURE | CONTACT | PRIVACY"]:["WORDMARK | SECTION NAVIGATION | FOUR LANGUAGES","INTRODUCTION + ACTIONS     |     ORIGINAL ARTWORK","ABOUT HEADING     |     BIOGRAPHY + FACTS","EDUCATION TIMELINE     |     CURRENT STUDY","THREE SUBJECT COLUMNS","PROJECT FILTERS + TWO-BY-TWO GRID","THREE HOBBY COLUMNS","FUTURE | CONTACT | PRIVACY"]
 let rh=(ht-24)/CGFloat(labels.count)
 for (i,t) in labels.enumerated(){let top=y+12+CGFloat(i)*rh
  pdf.setFillColor(NSColor(calibratedWhite:i%2==0 ? 0.93:0.97,alpha:1).cgColor);pdf.fill(CGRect(x:outerX+10,y:H-top-rh+5,width:outerW-20,height:rh-7));paint(attr(t,7.2,true,gray),outerX+17,top+10,outerW-34,rh-12)
 }
 y+=ht+12;paragraph(mobile ? "Low-fidelity mobile wireframe — 390 CSS px, stacked content and native links.":"Low-fidelity desktop wireframe — 1440 CSS px, two-column hero and project grid.",8,false,gray)
}
func diagram(_ kind:String){
 let ht:CGFloat=kind=="component" ? 270:280;ensure(ht);let top=y
 func box(_ title:String,_ x:CGFloat,_ t:CGFloat,_ w:CGFloat,_ h:CGFloat=34){
  pdf.setFillColor(NSColor(calibratedWhite:0.95,alpha:1).cgColor);pdf.fill(CGRect(x:x,y:H-t-h,width:w,height:h))
  pdf.setStrokeColor(gray.cgColor);pdf.setLineWidth(0.6);pdf.stroke(CGRect(x:x,y:H-t-h,width:w,height:h));paint(attr(title,8,true,ink),x+7,t+7,w-14,h-9)
 }
 func arrow(_ x1:CGFloat,_ t1:CGFloat,_ x2:CGFloat,_ t2:CGFloat){
  pdf.setStrokeColor(blue.cgColor);pdf.setLineWidth(0.8);pdf.move(to:CGPoint(x:x1,y:H-t1));pdf.addLine(to:CGPoint(x:x2,y:H-t2));pdf.strokePath()
  let angle=atan2(t2-t1,x2-x1),r:CGFloat=5
  for offset:CGFloat in [-0.5,0.5]{pdf.move(to:CGPoint(x:x2,y:H-t2));pdf.addLine(to:CGPoint(x:x2-r*cos(angle+offset),y:H-t2+r*sin(angle+offset)));pdf.strokePath()}
 }
 if kind=="component" {
  box("Translation JSON",margin+15,top,160);box("Python HTML generator",margin+290,top,185)
  arrow(margin+175,top+17,margin+290,top+17)
  box("Shared CSS + local SVGs",margin+15,top+77,160);box("Four static locale pages",margin+290,top+77,185)
  arrow(margin+382,top+34,margin+382,top+77);arrow(margin+175,top+94,margin+290,top+94)
  box("Optional menu + filters",margin+15,top+147,160);arrow(margin+175,top+164,margin+290,top+105)
  box("InfinityFree static hosting",margin+290,top+147,185);arrow(margin+382,top+111,margin+382,top+147)
  box("Visitor browser",margin+290,top+217,185);arrow(margin+382,top+181,margin+382,top+217)
  box("External project evidence",margin+15,top+217,160);arrow(margin+290,top+100,margin+175,top+225)
 } else {
  let xs:[CGFloat]=[margin+47,margin+182,margin+317,margin+452]
  for(i,title)in ["Visitor","Locale page","Enhancement","InfinityFree"].enumerated(){box(title,xs[i]-47,top,94)
   pdf.setStrokeColor(gray.cgColor);pdf.setLineDash(phase:0,lengths:[3,3]);pdf.move(to:CGPoint(x:xs[i],y:H-top-34));pdf.addLine(to:CGPoint(x:xs[i],y:H-top-260));pdf.strokePath();pdf.setLineDash(phase:0,lengths:[])
  }
  let messages:[(Int,Int,String)]=[(0,1,"Open section; select language"),(1,2,"If JS: retain safe section hash"),(2,1,"Destination keeps section"),(1,1,"Else: ordinary locale URL"),(1,3,"Request static translated page"),(3,0,"Return complete HTML")]
  for(i,m)in messages.enumerated(){let t=top+58+CGFloat(i)*35
   if m.0==m.1 {arrow(xs[m.0],t,xs[m.0]+25,t);arrow(xs[m.0]+25,t,xs[m.0]+25,t+13);arrow(xs[m.0]+25,t+13,xs[m.0],t+13);paint(attr(m.2,7.2,false,ink),xs[m.0]+30,t-4,195,22)}
   else {arrow(xs[m.0],t+10,xs[m.1],t+10);let lo=min(xs[m.0],xs[m.1]);paint(attr(m.2,7.0,false,ink),lo+4,t-12,abs(xs[m.1]-xs[m.0])-8,24)}
  }
 }
 y+=ht
}
startPage()
for block in doc["blocks"] as! [[String:Any]]{
 let type=block["type"] as? String ?? "p",text=block["text"] as? String ?? ""
 switch type {
 case "page":startPage()
 case "title":ensure(100);paragraph(text,34,false,ink,false,18)
 case "subtitle":paragraph(text,13,false,gray,false,18)
 case "h1":ensure(65);paragraph(text,20,true,blue,false,15)
 case "h2":ensure(50);paragraph(text,13,true,ink,false,10)
 case "code":paragraph(text,8.2,false,ink,true,12)
 case "transcript":paragraph(text,9.0,false,ink,true,12)
 case "table":table(block["headers"] as! [String],block["rows"] as! [[String]],(block["widths"] as? [Double] ?? []).map{CGFloat($0)})
 case "image":image(block["path"] as! String,block["caption"] as? String ?? "",CGFloat(block["maxHeight"] as? Double ?? 430))
 case "wireframe":wireframe(block["mobile"] as? Bool ?? false)
 case "diagram":diagram(block["kind"] as? String ?? "component")
 default:paragraph(text)
 }
}
pdf.endPDFPage();pdf.closePDF();print("Created \(args[2]) (\(page) pages)")
