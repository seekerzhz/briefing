# Briefing

Briefing is a daily editorial English reading product. It generates one reading issue with:

- English article
- Full Chinese translation
- Sentence-by-sentence analysis
- HTML email
- XeLaTeX PDF
- Local archive

## Run

```powershell
python -m pip install -e .
python main.py --date 2026-06-04
```

Generated files are stored under `archive/<year>/<date>/`.

## Architecture

```text
Scheduler
-> TopicPlanner
-> ArticleGenerator
-> TranslationGenerator
-> SentenceAnalysisGenerator
-> MarkdownParser
-> HtmlRenderer
-> LatexRenderer
-> PDFCompiler
-> MailSender
-> ArchiveManager
```

The default LLM provider is `mock`, so the project can run locally before real model and SMTP credentials are configured.

