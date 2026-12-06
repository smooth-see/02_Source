# InfinityFree deployment and verification

Use only free account, free subdomain and free SSL. Registration and password creation must be completed by the account owner. Do not send or put account/FTP credentials into chat, Git, screenshots or the submission.

1. Create an InfinityFree account; verify the email if requested.
2. Create one free hosting account and choose a free subdomain available in the actual UI. The final domain must be recorded from the account, not guessed.
3. Open the hosting File Manager and enter the domain's `htdocs` directory. Replace the default welcome page. Upload the contents of site/, keeping assets/ and .htaccess in place. If uploading a ZIP, extract it and ensure index.html is directly inside htdocs, not inside a nested site folder.
4. Use the panel's free SSL certificate workflow for this exact domain. Complete the displayed DNS validation and install the issued certificate. Wait for real DNS/certificate readiness.
5. Open https://<actual-domain>/ without bypassing certificate warnings. Only after HTTPS works, enable an HTTPS redirect using the host-supported setting. Test both HTTP and HTTPS.
6. Check en.html, kk.html, ru.html and ka.html, language context, every section, project links, assets, filters, mobile layout and custom 404 on the public origin. Confirm any .htaccess security directives are supported. If an optional directive causes HTTP 500, remove only the unsupported directive and document the limitation.
7. Record final URL, source commit/tag, actual timestamp, screenshots and browser observations in launch.json and 04_Demo.txt. Generate the final report from those facts.
8. Tag and archive the actual submitted release. Do not submit hosting, email, GitHub or personal passwords. No test credentials are needed: the portfolio has no login.

Known host limitations: free hosting provisioning/DNS/certificate delays and provider-added browser verification can affect external tools. Security-header configuration is an intention until verified in actual responses. External Railway/Colab/GitHub availability is controlled by those services.

## Actual release, 6 December 2026

The account owner created the free hosting account and password. The website was
uploaded using File Manager's Upload & Unzip directly into htdocs, with index.html
and assets/ at its root. Only deployable site files were uploaded.

Public URL: https://sayak-yedige.freedev.app/

Chrome opened this HTTPS origin without a certificate interstitial. No certificate
purchase, manual certificate bypass or separate certificate-install action was used.
The HTTP entry also ended at HTTPS in Chrome; that observation does not establish
the exact server redirect code. Command-line verification could not resolve the new
domain from its environment, so host response-header enforcement is not claimed.

The hosted receipt records all four languages at actual 360/390/768/1440px widths,
loaded hero artwork, working filters and mobile menu, safe language-section retention,
keyboard access to the skip link and the custom 404 with four recovery links.
Public screenshots and the source commit are included in the release package.
