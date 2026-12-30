"""Build the dependency-free portfolio from content.json."""
from pathlib import Path
import html
import json
import re
import base64

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / "content.json").read_text(encoding="utf-8"))
escape = lambda value: html.escape(str(value), quote=True)


def build_reconstruction_cover():
    """Arrange real experiment figures as a self-contained vector cover."""
    assets = ROOT / "assets"
    rendering = assets / "project-pixels-to-3d-rendering.png"
    geometry = assets / "project-pixels-to-3d-vggt.png"
    if not rendering.exists() or not geometry.exists():
        return
    rgb = 'data:image/png;base64,' + base64.b64encode(rendering.read_bytes()).decode('ascii')
    cloud = 'data:image/png;base64,' + base64.b64encode(geometry.read_bytes()).decode('ascii')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="470" viewBox="0 0 1200 470" role="img" aria-label="Actual 3D Gaussian Splatting rendering and VGGT reconstruction from the ROB599 Lab 1 experiments">
<rect width="1200" height="470" fill="white"/>
<svg x="0" y="14" width="590" height="441" viewBox="2014 66 990 740" preserveAspectRatio="xMidYMid meet" overflow="hidden"><image width="3015" height="817" href="{rgb}"/></svg>
<svg x="610" y="22" width="590" height="427" viewBox="1710 200 650 470" preserveAspectRatio="xMidYMid meet" overflow="hidden"><image width="2400" height="1400" href="{cloud}"/></svg></svg>'''
    (assets / "project-pixels-to-3d-cover.svg").write_text(svg, encoding="utf-8")


build_reconstruction_cover()


def inline(value):
    """Escape content, then support Markdown-style links and **bold** spans."""
    text = escape(value)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', text)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)


def page_head(title, prefix=""):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{escape(data['meta_description'])}"><title>{escape(title)} | {escape(data['short_name'])}</title><link rel="stylesheet" href="{prefix}style.css?v=portfolio-v2"><script src="{prefix}script.js?v=portfolio-v2" defer></script></head><body><a class="skip" href="#main">Skip to content</a>'''


def sidebar(prefix=""):
    nav = f'<a href="{prefix}about/">About Me</a><a href="{prefix}index.html#research">Research</a><a href="{prefix}projects/">Projects</a><a href="{prefix}index.html#resume">CV</a>'
    previous_role = f'<p class="previous-role"><a href="{prefix}{escape(data["previous_role_url"])}">{escape(data["previous_role"])}</a></p>'
    return f'''<aside class="sidebar"><a class="portrait-link" href="{prefix}index.html"><img class="portrait" src="{prefix}assets/{escape(data['profile_image'])}" alt="{escape(data['profile_image_alt'])}" width="200" height="200"></a><p class="site-brand">{escape(data['short_name'])}</p><p class="full-name">{escape(data['name'])}</p><p class="position"><span>{escape(data['role'])}</span><span>{escape(data['program'])}</span><strong>{escape(data['university'])}</strong></p>{previous_role}<nav aria-label="Main navigation">{nav}</nav><div class="socials"><a href="{escape(data['github'])}" aria-label="GitHub"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 19c-4 1-4-2-6-2m12 5v-4c0-1-.2-1.8-.8-2.3 3-.3 6-1.5 6-5.6 0-1.2-.4-2.3-1.1-3.1.1-.8.1-1.8-.5-3-1.8-.1-3.2.9-3.8 1.3a13 13 0 0 0-6.8 0C7.4 4.9 6 3.9 4.2 4c-.6 1.2-.6 2.2-.5 3C3 7.8 2.6 8.9 2.6 10.1c0 4.1 3 5.3 6 5.6-.5.5-.8 1.3-.8 2.3v4"/></svg></a><a href="{escape(data['linkedin'])}" aria-label="LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M7 10v7m0-10v.1M11 17v-7m0 3c0-4 6-4 6 0v4"/></svg></a><a href="mailto:{escape(data['email'])}" aria-label="Email"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="m3 6 9 7 9-7"/></svg></a></div><a class="email" href="mailto:{escape(data['email'])}">{escape(data['email'])}</a><p class="location">{escape(data['location'])}</p><button id="theme-toggle" class="theme-toggle" type="button" aria-pressed="false">Dark mode</button></aside>'''


def footer():
    return f'<footer>{escape(data["footer"]["copyright"])}<span>{escape(data["footer"]["tagline"])}</span></footer>'


def picture(item, prefix="", cover=False):
    if cover and item.get("cover_video"):
        poster_name = item.get("video_poster", item.get("cover_image", item.get("image", "")))
        poster = f' poster="{prefix}assets/{escape(poster_name)}"' if poster_name else ""
        fit = ' style="object-fit:contain"' if item.get("cover_fit") == "contain" else ""
        return f'<video class="project-cover-video"{fit} autoplay muted loop playsinline preload="metadata"{poster} aria-hidden="true"><source src="{prefix}videos/{escape(item["cover_video"])}" type="video/mp4"></video>'
    image_name = item.get("cover_image", item.get("image")) if cover else item.get("image")
    if not image_name:
        return '<div class="image-placeholder">Project image forthcoming</div>'
    note = f'<span class="image-note">{escape(item["image_note"])}</span>' if item.get("image_note") else ""
    styles = []
    if cover and item.get("cover_zoom"):
        styles.append(f'transform:scale({float(item["cover_zoom"]):.2f})')
    if cover and item.get("cover_fill"):
        styles.append('object-fit:cover')
        styles.append(f'object-position:{escape(item.get("cover_position", "center"))}')
    zoom = f' style="{";".join(styles)}"' if styles else ""
    alt = item.get("cover_alt", item.get("alt", item.get("title", item.get("name", "Project image")))) if cover else item.get("alt", item.get("title", item.get("name", "Project image")))
    return f'<img{zoom} src="{prefix}assets/{escape(image_name)}" alt="{escape(alt)}" loading="lazy">{note}'


def personal_map():
    places = data.get("personal_places", [])
    if not places:
        return ""
    countries = json.loads((ROOT / "assets/world-countries.geojson").read_text())
    def project(lon, lat):
        return ((lon + 180) * 1000 / 360, (85 - lat) * 430 / 145)
    outlines = []
    for feature in countries["features"]:
        if feature["properties"].get("ADMIN") == "Antarctica":
            continue
        geometry = feature["geometry"]
        polygons = geometry["coordinates"] if geometry["type"] == "MultiPolygon" else [geometry["coordinates"]]
        for polygon in polygons:
            rings = []
            for ring in polygon:
                points = [project(*point[:2]) for point in ring]
                rings.append("M" + "L".join(f'{x:.1f},{y:.1f}' for x, y in points) + "Z")
            outlines.append('<path d="' + "".join(rings) + '"/>')
    markers = []
    label_offsets = {"Taiwan": (32, 36), "Shanghai": (-65, -28), "Ningbo": (36, -8), "Nottingham": (16, -20), "Ann Arbor, Michigan": (-38, 32), "Bangkok": (-30, 38)}
    for place in places:
        x, y = project(place["longitude"], place["latitude"])
        city = escape(place["city"])
        dx, dy = label_offsets.get(place["city"], (14, -16))
        lx, ly = x + dx, y + dy
        markers.append(f'<g class="map-place"><title>{city}</title><circle class="map-halo" cx="{x:.1f}" cy="{y:.1f}" r="11"/><circle class="map-dot" cx="{x:.1f}" cy="{y:.1f}" r="3.5"/><path class="map-leader" d="M{x:.1f},{y:.1f} L{lx:.1f},{ly:.1f}"/><text x="{lx:.1f}" y="{ly - 5:.1f}" text-anchor="middle">{city}</text></g>')
    labels = "".join(f'<li>{escape(place["city"])}</li>' for place in places)
    return '<section class="places-lived"><h3>' + escape(data.get("personal_map_heading", "Places I’ve lived")) + '</h3><div class="world-map"><svg viewBox="0 0 1000 430" role="img" aria-labelledby="world-map-title"><title id="world-map-title">Places I have lived: ' + escape(", ".join(place["city"] for place in places)) + '</title><rect width="1000" height="430" fill="white"/><g class="map-land">' + "".join(outlines) + '</g>' + "".join(markers) + '</svg></div><ul class="place-names">' + labels + '</ul><p class="map-credit">Map outlines: <a href="https://www.naturalearthdata.com/">Natural Earth</a>.</p></section>'


def gallery_item(item, prefix="../../"):
    heading = f'<h3>{escape(item["title"])}</h3>' if item.get("title") else ""
    caption = f'<figcaption>{escape(item["caption"])}</figcaption>' if item.get("caption") else ""
    if item.get("video"):
        poster = f' poster="{prefix}assets/{escape(item["poster"])}"' if item.get("poster") else ""
        media = f'<video controls muted loop playsinline preload="metadata"{poster}><source src="{prefix}videos/{escape(item["video"])}" type="video/mp4"></video>'
    else:
        media = f'<img src="{prefix}assets/{escape(item["image"])}" alt="{escape(item.get("alt", "Project media"))}" loading="lazy">'
    layout = ' style="grid-column:1/-1"' if item.get("wide") else ""
    return f'<figure{layout}>{heading}{media}{caption}</figure>'


def logo_entry(item, css_class="entry-row"):
    bullets = "<ul>" + "".join(f"<li>{inline(line)}</li>" for line in item.get("bullets", [])) + "</ul>" if item.get("bullets") else ""
    summary = f'<p class="entry-summary">{inline(item["summary"])}</p>' if item.get("summary") else ""
    detail = f'<p class="entry-detail">{inline(item["detail"])}</p>' if item.get("detail") else ""
    company_href = f'companies/{escape(item["company_slug"])}/' if item.get("company_slug") else ""
    logo = f'<img src="assets/{escape(item["logo"])}" alt="{escape(item["logo_alt"])}" loading="lazy">'
    logo = f'<a href="{company_href}" aria-label="View project work at {escape(item["name"])}">{logo}</a>' if company_href else logo
    name = f'<a href="{company_href}">{escape(item["name"])}</a>' if company_href else escape(item["name"])
    prompt = f'<a class="company-project-hint" href="{company_href}">View project work from this company →</a>' if company_href else ""
    return f'''<article class="{css_class}"><div class="logo-frame">{logo}</div><div class="entry-content"><div class="entry-heading"><div><h3>{name}</h3><p class="role">{escape(item['role'])}</p>{prompt}</div><span class="dates">{escape(item['dates'])}</span></div>{detail}{summary}{bullets}</div></article>'''


def ordered_projects():
    projects_by_slug = {project["slug"]: project for project in data["projects"]}
    ordered_slugs = data.get("project_order", [])
    projects = [projects_by_slug[slug] for slug in ordered_slugs if slug in projects_by_slug]
    projects += [project for project in data["projects"] if project["slug"] not in ordered_slugs]
    return projects


def project_card(project, prefix="", href_prefix="projects/"):
    tags = "".join(f"<span>{escape(tag)}</span>" for tag in project["keywords"])
    categories = " ".join(project["categories"])
    time = f'<p class="project-time">{escape(project["time"])}</p>' if project.get("time") else ""
    href = f'{href_prefix}{escape(project["slug"])}/'
    return f'<article class="media-row project-row" data-categories="{escape(categories)}"><a class="media" href="{href}" aria-label="View {escape(project["name"])} project">{picture(project, prefix, cover=True)}</a><div><h3><a href="{href}">{escape(project["name"])}</a></h3><p class="project-affiliation">{escape(project["affiliation"])}</p>{time}<p>{inline(project.get("card_summary", project["summary"]))}</p><div class="tags">{tags}</div></div></article>'


def project_section(title, content):
    if not content:
        return ""
    if isinstance(content, list):
        body = '<ul class="contribution-list">' + "".join(f'<li>{inline(item)}</li>' for item in content) + '</ul>'
    else:
        body = f'<p>{inline(content)}</p>'
    return f'<section class="project-evidence"><h3>{escape(title)}</h3>{body}</section>'


def case_study_sections(project):
    sections = []
    for item in project.get("case_study", []):
        body = "".join(f'<p>{inline(text)}</p>' for text in item.get("paragraphs", []))
        if item.get("bullets"):
            body += '<ul class="contribution-list">' + "".join(f'<li>{inline(text)}</li>' for text in item["bullets"]) + '</ul>'
        if item.get("table"):
            table = item["table"]
            headings = "".join(f'<th scope="col">{escape(cell)}</th>' for cell in table["headers"])
            rows = "".join('<tr>' + f'<th scope="row">{escape(row[0])}</th>' + "".join(f'<td>{escape(cell)}</td>' for cell in row[1:]) + '</tr>' for row in table["rows"])
            body += f'<div class="evidence-table-wrap" role="region" aria-label="{escape(table["caption"])}" tabindex="0"><table class="evidence-table"><caption>{escape(table["caption"])}</caption><thead><tr>{headings}</tr></thead><tbody>{rows}</tbody></table></div>'
        if item.get("source_page"):
            document = project["documents"][0]
            href = '../../assets/' + escape(document["file"]) + '#page=' + str(item["source_page"])
            label = item.get("source_label", f'Report · page {item["source_page"]}')
            body += f'<p class="evidence-source"><a href="{href}" target="_blank" rel="noopener noreferrer">{escape(label)} ↗</a></p>'
        sections.append(f'<section class="project-evidence"><h3>{escape(item["title"])}</h3>{body}</section>')
    return "".join(sections)



# Portfolio editorial redesign. Canonical project copy and evidence remain in content.json.
def redesign_homepage(page):
    sections = {m.group(1): m.group(0) for m in re.finditer(r'<section id="([^"]+)">[\s\S]*?</section>', page)}
    hero = f'''<section class="landing" aria-labelledby="hero-title">
        <div class="landing-heading"><div><p class="kicker">Sean Lin / Robotics &amp; autonomous systems</p><h1 id="hero-title">Autonomy.<br>Engineered for<br><em>the real world.</em></h1></div>
        <div class="landing-intro"><p>I develop safe, intelligent robotic systems for the air and beyond, connecting planning, control and perception with physical hardware.</p><div class="landing-actions"><a class="action-primary" href="#projects">Explore my work</a><a class="action-secondary" href="#resume">View CV</a></div></div></div>
        <figure class="landing-visual"><img src="assets/portfolio-editorial-hero.png" alt="Illustrative research quadrotor and electronic components photographed on a light engineering studio surface" fetchpriority="high">
        <div class="profile-overlay"><img src="assets/{escape(data['profile_image'])}" alt="{escape(data['profile_image_alt'])}"><div><strong>Sean Lin</strong><span>Robotics researcher &amp; engineer</span><span>University of Michigan</span></div></div>
        <figcaption>Illustrative hardware concept · AI-generated</figcaption></figure>
        <div class="affiliation-strip"><div><span>Current research</span><strong>University of Michigan</strong></div><div><span>Previous experience</span><strong>Apple · Bellwether Industries</strong></div><div><span>Based in</span><strong>Ann Arbor, Michigan</strong></div></div>
    </section>'''
    specs = [
        ("seamlis","SEAMLiS","Safety-critical autonomy","Hardware validation · arXiv preprint","portfolio-swarm-concept.png","Concept visualization · AI-generated"),
        ("gaussian-aerial","3DGS visual autonomy","Learning-based flight control","90/100 simulated validation flights","project-gaussian-aerial-lab.jpg","Flight-testing laboratory"),
        ("safe-visual-navigation","Cooperative aerial transport","Multi-robot planning & control","Four-quadrotor simulation","project-safe-visual-navigation-transport.jpg","Simulation demonstration"),
        ("uncertainty-aware-dino-wm","Uncertainty-aware world models","Visual planning & risk evaluation","723 → 299 collision events across 150 runs","project-uncertainty-dino-wm.png","Concept illustration"),
        ("gnn-robustness","GNN network robustness","Distributed multi-robot systems","Ongoing research","project-gnn-robustness-navigation.png","Concept illustration"),
        ("teg-slam","TEG-SLAM","Dynamic 3D reconstruction","Dynamic scene mapping and tracking","project-teg-slam-pipeline.png","Project pipeline")]
    cards = []
    for i,(slug,title,discipline,result,asset,note) in enumerate(specs):
        project=projects_by_slug[slug]
        href=f'projects/{slug}/'
        desc=inline(project.get("card_summary",project["summary"]))
        visual=f'<img src="assets/{asset}" alt="{escape(title)} — {escape(note)}" loading="lazy">'
        fit="photo" if i<3 else "diagram"
        cards.append(f'''<article class="showcase-project {fit}"><a class="showcase-media" href="{href}" aria-label="View {escape(title)} case study">{visual}<span class="media-caption">{escape(note)}</span></a><div class="showcase-copy"><p class="discipline">{escape(discipline)}</p><h3><a href="{href}">{escape(title)}</a></h3><p class="showcase-result">{escape(result)}</p><p class="showcase-description">{desc}</p><a class="text-link" href="{href}">Read case study <span aria-hidden="true">→</span></a></div></article>''')
    work = '<section id="projects" class="showcase"><div class="section-intro"><div><p class="kicker">Selected work</p><h2>From theory<br>to flight.</h2></div><div><p>Six projects across safe autonomy, visual intelligence and multi-robot coordination.</p><a class="text-link" href="projects/">Explore all '+str(len(data["projects"]))+' projects <span aria-hidden="true">→</span></a></div></div><div class="showcase-grid">'+"".join(cards)+'</div></section>'
    research = sections["research"].replace("<h2>Research &amp; Publications</h2>",'<div class="section-intro"><div><p class="kicker">Research</p><h2>Research &amp;<br>publications.</h2></div><p>Published, ongoing and earlier work.</p></div>')
    experience = sections["experience"].replace("<h2>Experience</h2>",'<div class="section-intro"><div><p class="kicker">Background</p><h2>Where I’ve<br>worked.</h2></div><p>Industry engineering and research experience.</p></div>')
    about = sections["about"].replace("<h2>About</h2>",'<h2>About me.</h2>').replace("</section>",'<a class="text-link" href="about/">More about me <span aria-hidden="true">→</span></a></section>')
    orbit = '''<section class="orbit-feature"><div class="orbit-content"><p class="kicker">Independent project · In development</p><h2>ORBITS 001</h2><p>Exploring how large-scale autonomous aerial vehicles can operate in urban airspace through interactive simulation.</p><a class="text-link" href="https://github.com/Sean-THL/ORBIT-001">Explore repository <span aria-hidden="true">→</span></a></div><div class="orbit-art"><img src="assets/portfolio-visual-autonomy-concept.png" alt="Concept visualization of autonomous flight through illuminated gates" loading="lazy"><span>Concept visualization · AI-generated</span></div></section>'''
    # Keep the complete source material accessible without turning the landing page into a long CV.
    background = '<div class="background-grid">'+sections["education"]+sections["skills"]+'</div>'+sections["news"]
    contact = '<section id="resume" class="contact-panel"><div><p class="kicker">Get in touch</p><h2>Let’s build<br>what’s next.</h2><a class="contact-email" href="mailto:'+escape(data["email"])+'">'+escape(data["email"])+'</a></div><div><h3>Download résumé</h3><div class="resume-links">'+ "".join(f'<a href="assets/{escape(item["file"])}" download>{escape(item["label"])}</a>' for item in data["resumes"])+'</div><div class="contact-social"><a href="'+escape(data["github"])+'">GitHub</a><a href="'+escape(data["linkedin"])+'">LinkedIn</a></div></div></section>'
    main='<main id="main">'+hero+work+research+orbit+experience+'<div class="about-feature"><div class="about-photo"><img src="assets/'+escape(data["profile_image"])+'" alt="'+escape(data["profile_image_alt"])+'" loading="lazy"></div>'+about+'</div>'+background+contact+footer()+'</main>'
    return re.sub(r'<main id="main">[\s\S]*?</main>',lambda _:main,page).replace('<body>', '<body class="home-editorial">').replace('style.css?v=portfolio-v2','style.css?v=portfolio-editorial').replace('script.js?v=portfolio-v2','script.js?v=portfolio-editorial').replace('href="index.html#research"','href="#research"').replace('href="index.html#resume"','href="#resume"')

parts = [page_head("Robotics & Autonomous Systems"), '<div class="layout">', sidebar(), '<main id="main">']
parts += ['<section id="about"><h2>About</h2>'] + [f'<p>{inline(text)}</p>' for text in data["about"]]
parts += [f'<p class="interest-line"><strong>Research interests</strong> &nbsp; {escape(" · ".join(data["research_interests"]))}</p></section>']
parts += ['<section id="news"><h2>News</h2><ul class="news">'] + [f'<li><span class="news-date">{escape(item["date"])}</span><span>{inline(item["text"])}</span></li>' for item in data["news"]]
parts += ['</ul></section><section id="research"><h2>Research &amp; Publications</h2>']
for publication in data["publications"]:
    authors = escape(publication.get("authors", "")).replace("T.-H. Lin", "<strong>T.-H. Lin</strong>")
    authors_line = f'<p class="authors">{authors}</p>' if authors else ""
    summary_line = f'<p>{inline(publication["summary"])}</p>' if publication.get("summary") else ""
    publication_href = escape(publication.get("url", f'projects/{publication["project"]}/'))
    external = ' target="_blank" rel="noopener noreferrer"' if publication.get("url") else ""
    parts.append(f'<article class="media-row publication"><a class="media" href="{publication_href}"{external}>{picture(publication)}</a><div><h3><a href="{publication_href}"{external}>{escape(publication["title"])}</a></h3>{authors_line}{summary_line}<p class="status">{escape(publication["status"])}</p></div></article>')
project_filters = (("all", "All"), ("control", "Control & Planning"), ("perception", "Perception & Sensing"), ("mechatronics", "Mechanical Design"))
filter_buttons = "".join(f'<button type="button" data-filter="{key}" aria-pressed="{str(key == "all").lower()}">{escape(label)}</button>' for key, label in project_filters)
featured_slugs = data.get("featured_projects", [])
projects_by_slug = {project["slug"]: project for project in data["projects"]}
featured_projects = [projects_by_slug[slug] for slug in featured_slugs if slug in projects_by_slug]
parts += [f'</section><section id="projects"><div class="heading-row"><h2>Selected Projects</h2><span id="project-count">{len(featured_projects)} projects</span></div>']
parts += [project_card(project) for project in featured_projects]
parts += [f'<p class="all-projects-link"><a href="projects/">View all {len(data["projects"])} projects →</a></p>']
parts += ['</section><section id="experience"><h2>Experience</h2><h3 class="subsection-title">Work Experience</h3>'] + [logo_entry(item, "entry-row experience-row") for item in data["experience"]]
parts += ['<h3 class="subsection-title">Research Experience</h3>'] + [logo_entry(item, "entry-row research-row") for item in data["research"]]
parts += ['</section><section id="education"><h2>Education</h2>'] + [logo_entry(item, "entry-row education-row") for item in data["education"]]
parts += ['</section><section id="skills"><h2>Skills</h2><dl class="skills">']
for skill in data["skills"]:
    parts.append(f'<dt>{escape(skill["category"])}</dt><dd>{escape(skill["items"])}</dd>')
parts += ['</dl></section><section id="resume"><h2>Résumé</h2><p>Download a résumé:</p><div class="resume-links">'] + [f'<a href="assets/{escape(item["file"])}" download>{escape(item["label"])}</a>' for item in data["resumes"]]
parts += ['</div></section>', footer(), '</main></div></body></html>']
(ROOT / "index.html").write_text(redesign_homepage("".join(parts)), encoding="utf-8")

about_target = ROOT / "about"
about_target.mkdir(parents=True, exist_ok=True)
about_body = page_head("About Me", "../") + '<div class="layout">' + sidebar("../") + '<main id="main" class="about-page"><header class="personal-header"><p class="about-eyebrow">About Me</p><h2>' + escape(data["name"]) + '</h2><p>' + inline(data.get("personal_intro", "")) + '</p></header>'
about_body += personal_map()
about_body += '<div class="personal-hobbies-intro">' + "".join(f'<p>{inline(text)}</p>' for text in data.get("personal_about", [])) + '</div>'
for index, interest in enumerate(data.get("personal_interests", [])):
    images = "".join(f'<img src="../assets/{escape(image["file"])}" alt="{escape(image["alt"])}" style="object-position:{escape(image.get("position", "center"))}" loading="lazy">' for image in interest.get("images", []))
    about_body += f'<section class="personal-interest{" reverse" if index % 2 else ""}"><div class="personal-interest-media count-{len(interest.get("images", []))}">{images}</div><div class="personal-interest-copy"><h3>{escape(interest["title"])}</h3><p>{inline(interest["summary"])}</p></div></section>'
other_interests = "".join(f'<li>{escape(interest)}</li>' for interest in data.get("other_interests", []))
about_body += '<section class="other-interests"><h3>Other interests</h3><ul>' + other_interests + '</ul></section>' + footer() + '</main></div></body></html>'
(about_target / "index.html").write_text(about_body, encoding="utf-8")

projects_target = ROOT / "projects"
projects_target.mkdir(parents=True, exist_ok=True)
all_projects = ordered_projects()
catalog = page_head("Projects", "../") + '<div class="layout">' + sidebar("../") + '<main id="main" class="project-catalog"><header class="catalog-header"><p class="about-eyebrow">Complete portfolio</p><div class="heading-row"><h2>Projects</h2><span id="project-count">' + str(len(all_projects)) + ' projects</span></div><p>Research and engineering work across planning and control, perception, and mechanical design.</p></header><div class="filters" role="group" aria-label="Filter all projects">' + filter_buttons + '</div>'
catalog += "".join(project_card(project, "../", "") for project in all_projects)
catalog += footer() + '</main></div></body></html>'
(projects_target / "index.html").write_text(catalog, encoding="utf-8")

for company in data.get("company_projects", []):
    target = ROOT / "companies" / company["slug"]
    target.mkdir(parents=True, exist_ok=True)
    company_body = page_head(f'{company["name"]} project work', "../../") + '<div class="layout">' + sidebar("../../") + '<main id="main" class="company-detail"><a class="back-link" href="../../index.html#experience">← Work experience</a><header class="company-detail-header"><img src="../../assets/' + escape(company["logo"]) + '" alt="' + escape(company["logo_alt"]) + '"><div><p class="about-eyebrow">Selected internship work</p><h2>' + escape(company["name"]) + '</h2><p class="company-detail-role">' + escape(company["role"]) + ' · ' + escape(company["dates"]) + '</p><p>' + inline(company["intro"]) + '</p><p class="company-confidentiality">' + inline(company["note"]) + '</p></div></header>'
    if company.get("image"):
        company_body += '<figure class="detail-image"><img src="../../assets/' + escape(company["image"]) + '" alt="' + escape(company.get("image_alt", company["name"])) + '"><figcaption>' + escape(company.get("image_caption", "")) + '</figcaption></figure>'
    company_body += '<section class="company-project-list"><h3>Project work</h3>'
    for index, project in enumerate(company["projects"], 1):
        company_body += f'<article class="company-project"><span>{index:02d}</span><div><h3>{escape(project["title"])}</h3><p>{inline(project["summary"])}</p></div></article>'
    company_body += '</section>' + footer() + '</main></div></body></html>'
    (target / "index.html").write_text(company_body, encoding="utf-8")

for project in data["projects"]:
    target = ROOT / "projects" / project["slug"]
    target.mkdir(parents=True, exist_ok=True)
    body = page_head(project["name"], "../../") + '<div class="layout">' + sidebar("../../") + '<main id="main" class="project-detail"><a class="back-link" href="../">← All projects</a><p class="category">' + escape(project["category"]) + '</p><h2>' + escape(project["name"]) + '</h2><p class="detail-lead">' + inline(project["summary"]) + '</p>'
    if project.get("documents"):
        body += '<section class="project-documents"><h3>Project documents</h3>'
        for document in project["documents"]:
            document_href = '../../assets/' + escape(document["file"])
            body += f'<p><a href="{document_href}" target="_blank" rel="noopener noreferrer">{escape(document["label"])}</a> · <a href="{document_href}" download>Download PDF</a></p>'
        body += '</section>'
    if project.get("image"):
        body += '<figure class="detail-image">' + picture(project, "../../") + f'<figcaption>{escape(project.get("caption", ""))}</figcaption></figure>'
    if project.get("gallery"):
        body += '<div class="project-gallery">' + "".join(gallery_item(item) for item in project["gallery"]) + '</div>'
    if project.get("research_question"):
        body += project_section("Research question", project.get("research_question"))
        body += project_section("My contribution", project.get("my_contribution"))
        body += project_section("Results & current status", project.get("results_status"))
    else:
        body += '<section><h3>Project overview</h3>' + "".join(f'<p>{inline(text)}</p>' for text in project["paragraphs"]) + '</section>'
    body += case_study_sections(project)
    body += footer() + '</main></div></body></html>'
    (target / "index.html").write_text(body, encoding="utf-8")

print(f'Built homepage, {len(data["projects"])} project pages and {len(data.get("company_projects", []))} company pages.')
