from pathlib import Path
from jinja2 import Environment, FileSystemLoader
import shutil

ROOT = Path(__file__).resolve().parent

PAGES = ROOT / "pages"
TEMPLATES = ROOT / "templates"
STATIC = ROOT / "static"
DIST = ROOT / "dist"

# Configure Jinja2 to find templates in both directories.
env = Environment(
    loader=FileSystemLoader([PAGES, TEMPLATES]),
    autoescape=True
)

# Create the output directory.
DIST.mkdir(exist_ok=True)

# Process each HTML page.
for source in PAGES.glob("*.html"):
    template = env.get_template(source.name)
    output = template.render()

    destination = DIST / source.name
    destination.write_text(output, encoding="utf-8")

    print(f"Generated {destination.name}")

shutil.copytree(
    STATIC,
    DIST,
    dirs_exist_ok=True
)