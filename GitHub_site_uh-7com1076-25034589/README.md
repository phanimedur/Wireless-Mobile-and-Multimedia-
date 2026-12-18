# UH 7COM1076 Demo Site - Student 25034589

Static website for Task 3 of the 7COM1076 Wireless Mobile and Multimedia
Networking coursework. The site is hosted on render.com and reached from
host H1 in a Mininet linear topology via NAT.

## Files

| File        | Purpose                                                     |
|-------------|-------------------------------------------------------------|
| index.html  | Entry point, two sections, accessible header and footer     |
| style.css   | Deep-navy, slate and warm-accent palette, responsive layout |
| README.md   | Deployment instructions                                     |

## Deployment

1. Create a public GitHub repository and commit the three files to `main`.
2. Sign in to render.com, choose "New +" then "Static Site".
3. Connect the GitHub repository. Publish directory: `.`. Build command: none.
4. Render assigns a `*.onrender.com` subdomain. The expected URL is
   `https://uh-7com1076-25034589.onrender.com`.
5. From the Mininet H1 xterm, confirm reachability:
   ```
   curl -I https://uh-7com1076-25034589.onrender.com
   lynx https://uh-7com1076-25034589.onrender.com
   ```
