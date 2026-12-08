itacloud public site kit (https://itacloud.netlify.app, Netlify project "itacloud")
1. Save build.py.txt as build.py and template.html.txt as template.html in one folder.
2. Write decks.json there: a JSON array, newest first, of {"id": <YouTube video id>, "title", "summary", "duration": seconds, "published": "YYYY-MM-DD", "slides": [{"t","title","bullets","key"}]}. See decks-example.json.txt.
3. python3 build.py  -> writes site/ (index.html, robots.txt, sitemap.xml, googlec27b5ae84f6de186.html). Never drop the google file: it keeps Search Console verified.
4. cd site && zip ../itacloud.zip index.html robots.txt sitemap.xml googlec27b5ae84f6de186.html
5. Deploy: in the built-in browser open https://app.netlify.com/projects/itacloud/deploys, then in the page run JS that decodes the zip's base64 into a File named itacloud.zip, puts it in input#dropzone-file-upload via DataTransfer and dispatches a bubbling "change" event. Wait ~10 s, then check https://itacloud.netlify.app shows the new deck title.
