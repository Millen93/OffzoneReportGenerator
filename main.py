from markdown import markdown
from bs4 import BeautifulSoup, Tag
from docxtpl import DocxTemplate
from glob import glob
from json import dumps

def pythonify(textMarkdown):
    out = {}
    textHtml = markdown(textMarkdown)
    textSoup = BeautifulSoup(textHtml, "html.parser")
    for tag in textSoup.find_all():
        if tag.name != 'strong':
            tag.unwrap()
    for strongTag in textSoup.find_all('strong'):
        key = strongTag.text.strip()
        siblingsTexts = []
        for sibling in strongTag.next_siblings:
            if isinstance(sibling, Tag) and sibling.name == 'strong':
                break
            if isinstance(sibling, str):
                text = sibling.strip()
                if text:
                    siblingsTexts.append(text)
            elif isinstance(sibling, Tag):
                text = sibling.get_text(strip=True)
                if text:
                    siblingsTexts.append(text)
        if len(siblingsTexts) == 1:
            value = siblingsTexts[0]
        else:
            value = siblingsTexts
        out[key] = value
    return out

settingsMarkdownPath = 'settings.md'
issueTemplateMarkdownPath = 'issueTemplate.md'
issueMarkdownPath = 'sqlInjeciton.md'

with open(settingsMarkdownPath) as f:
    settingsMarkdown = f.read()

with open(issueTemplateMarkdownPath) as f:
    issueTemplateMarkdown = f.read()

project = pythonify(settingsMarkdown)
project['issues'] = {}

issueTemplate = pythonify(issueTemplateMarkdown)

for issueMarkdownPath in glob("./issues/*.md"):
    with open(issueMarkdownPath) as f:
        issueMarkdown = f.read()
    issue = pythonify(issueMarkdown)
    project['issues'][issue['name']] = issue

doc = DocxTemplate("/mnt/c/Users/User27019818/Downloads/template.docx")
doc.render(project)
doc.save("output.docx")