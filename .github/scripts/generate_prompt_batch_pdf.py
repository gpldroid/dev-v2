from generate_ai_books_pdf import BOOKS, main

BOOKS.clear()
BOOKS.extend([
    {"file":"book-04-cinema-prompts.md","folder":"book-01-cinema-prompts","pdf":"cinema-prompts.pdf","title":"موسوعة أوامر السينما وصناعة الأفلام","subtitle":"من الفكرة واللقطة إلى الصوت والتسليم","cover":"book-cinema-prompts.svg","footer":"موسوعة أوامر السينما وصناعة الأفلام"},
    {"file":"book-05-photography-prompts.md","folder":"book-02-photography-prompts","pdf":"photography-prompts.pdf","title":"موسوعة أوامر التصوير الفوتوغرافي","subtitle":"التكوين والضوء والتخصصات وسير العمل","cover":"book-photography-prompts.svg","footer":"موسوعة أوامر التصوير الفوتوغرافي"},
    {"file":"book-06-design-architecture-prompts.md","folder":"book-03-design-architecture-prompts","pdf":"design-architecture-prompts.pdf","title":"موسوعة أوامر التصميم والعمارة","subtitle":"من تحليل الموقع إلى التوثيق والمراجعة","cover":"book-design-architecture-prompts.svg","footer":"موسوعة أوامر التصميم والعمارة"},
])

if __name__ == "__main__":
    main()
