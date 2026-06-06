import React from "react";
import ReactDOM from "react-dom/client";
import { Archive, ChevronRight, Mail, Search } from "lucide-react";
import "./styles.css";

type Issue = {
  date: string;
  category: string;
  title: string;
  angle: string;
  excerpt: string;
  wordCount: number;
  readTime: number;
  difficulty: string;
};

const recentIssues: Issue[] = [
  {
    date: "2026-06-04",
    category: "法律教育",
    title: "A rule written for the playground",
    angle: "规则如何帮助学生理解公平与责任",
    excerpt:
      "A small rule can make room for people who arrive late, speak softly, or need time to decide.",
    wordCount: 218,
    readTime: 5,
    difficulty: "B2",
  },
  {
    date: "2026-06-03",
    category: "商业经济",
    title: "The shop that learned to wait",
    angle: "耐心、库存与小生意的现金流",
    excerpt:
      "The owner discovered that waiting was not a weakness, but a quiet part of good judgment.",
    wordCount: 195,
    readTime: 4,
    difficulty: "B1",
  },
  {
    date: "2026-06-02",
    category: "科技",
    title: "When a small tool changes a classroom",
    angle: "技术进入课堂时应服务注意力而非取代思考",
    excerpt:
      "The screen was useful only when it helped students notice the question in front of them.",
    wordCount: 232,
    readTime: 5,
    difficulty: "B2",
  },
];

function OwlMark() {
  return (
    <svg width="28" height="28" viewBox="0 0 32 32" fill="none" aria-hidden="true">
      <circle cx="16" cy="16" r="14" stroke="currentColor" strokeWidth="1.5" />
      <circle cx="12" cy="14" r="3" fill="currentColor" />
      <circle cx="20" cy="14" r="3" fill="currentColor" />
      <circle cx="12" cy="14" r="1" fill="#FFFFFF" />
      <circle cx="20" cy="14" r="1" fill="#FFFFFF" />
      <path
        d="M14 20C14 20 15 22 16 22C17 22 18 20 18 20"
        stroke="currentColor"
        strokeLinecap="round"
        strokeWidth="1.5"
      />
    </svg>
  );
}

function App() {
  const today = recentIssues[0];

  return (
    <main className="min-h-screen bg-ios-bg-primary text-ios-text-primary">
      <header className="border-b border-ios-separator">
        <div className="mx-auto flex max-w-content items-center justify-between px-6 py-5 md:px-12">
          <div className="flex items-center gap-3">
            <OwlMark />
            <span className="font-serif text-lg font-semibold">Briefing</span>
          </div>
          <nav className="flex items-center gap-2">
            <button className="icon-button" aria-label="Search">
              <Search size={18} strokeWidth={1.5} />
            </button>
            <button className="icon-button" aria-label="Archive">
              <Archive size={18} strokeWidth={1.5} />
            </button>
          </nav>
        </div>
      </header>

      <section className="mx-auto grid max-w-content gap-10 px-6 py-10 md:px-12 lg:grid-cols-[1fr_320px] lg:py-14">
        <article className="max-w-reading">
          <div className="mb-4 flex items-center gap-3">
            <span className="topic-badge">{today.category}</span>
            <span className="text-ios-footnote text-ios-text-tertiary">{today.date}</span>
          </div>

          <h1 className="font-serif text-ios-large-title font-semibold md:text-[40px]">
            {today.title}
          </h1>

          <p className="mt-4 font-serif text-ios-title-3 italic text-ios-text-secondary">
            {today.angle}
          </p>

          <div className="mt-5 flex items-center gap-2 text-ios-footnote text-ios-text-tertiary">
            <span className="difficulty-badge">{today.difficulty}</span>
            <span>·</span>
            <span>{today.wordCount} words</span>
            <span>·</span>
            <span>{today.readTime} min read</span>
          </div>

          <div className="mt-10 border-y border-ios-separator py-8">
            <div className="reading-text">
              <p>
                On a cloudy morning in June, a teacher asked her students to look at a new rule on
                the classroom wall. It said that every group must leave one chair empty during
                discussion. At first, the students thought the rule was strange.
              </p>
              <p>
                The teacher did not explain it immediately. She asked them to begin their work and
                notice what happened. Soon, one quiet student moved closer to the empty chair and
                joined a group that had already started.
              </p>
              <p>
                By the end of the lesson, the class understood the point. Fairness is not only a big
                word in a law book. Sometimes it is a simple space kept open before anyone asks for
                it.
              </p>
            </div>
          </div>

          <section className="-mx-6 mt-8 bg-ios-bg-secondary px-6 py-8 md:-mx-12 md:px-12">
            <div className="section-label mb-4">Translation</div>
            <div className="translation-text">
              <p>
                六月一个多云的早晨，一位老师让学生看教室墙上的一条新规则：每个小组讨论时，都必须留出一把空椅子。
              </p>
              <p>
                老师没有立刻解释。她让学生先开始讨论，并观察会发生什么。很快，一个平时不太说话的学生靠近那把空椅子，加入了一个已经开始讨论的小组。
              </p>
              <p>
                课程结束时，全班明白了这条规则的意义。公平不只是法律书里的大词。有时候，它是在别人开口之前，就提前留出的一点空间。
              </p>
            </div>
          </section>

          <section className="mt-8">
            <div className="section-label mb-4">Sentence Analysis</div>
            <article className="sentence-card">
              <div className="sentence-number">Sentence 1</div>
              <div className="sentence-original">
                On a cloudy morning in June, a teacher asked her students to look at a new rule on
                the classroom wall.
              </div>
              <div className="sentence-translation">
                六月一个多云的早晨，一位老师让学生看教室墙上的一条新规则。
              </div>
              <div className="analysis-block">
                <div className="analysis-label">Vocabulary</div>
                <div className="analysis-content">
                  <span className="word-note">
                    <span className="word">cloudy</span>
                    <span className="phonetic">/klaudi/</span>
                    <span className="meaning">多云的</span>
                  </span>
                  <span className="word-note">
                    <span className="word">rule</span>
                    <span className="phonetic">/ru:l/</span>
                    <span className="meaning">规则</span>
                  </span>
                </div>
              </div>
            </article>
            <button className="btn-secondary mt-4 w-full">
              View All 10 Sentences
              <ChevronRight size={16} className="ml-1" />
            </button>
          </section>
        </article>

        <aside className="lg:border-l lg:border-ios-separator lg:pl-8">
          <section className="border-b border-ios-separator pb-8">
            <div className="section-label mb-4">Subscribe</div>
            <p className="mb-4 text-ios-subhead text-ios-text-secondary">
              Get Briefing delivered to your inbox every morning.
            </p>
            <div className="flex gap-2">
              <input
                className="input-field flex-1"
                type="email"
                placeholder="you@example.com"
                aria-label="Email"
              />
              <button className="btn-primary" aria-label="Subscribe">
                <Mail size={18} />
              </button>
            </div>
          </section>

          <section className="py-8">
            <div className="section-label mb-5">Recent 7 Days</div>
            <div className="divide-y divide-ios-separator">
              {recentIssues.map((issue) => (
                <a
                  className="-mx-4 block px-4 transition-colors hover:bg-ios-bg-secondary"
                  href="#"
                  key={issue.date}
                >
                  <article className="article-card">
                    <div className="flex items-center gap-2 text-ios-caption text-ios-text-tertiary">
                      <span>{issue.date}</span>
                      <span>·</span>
                      <span>{issue.category}</span>
                    </div>
                    <h3 className="mt-2 font-serif text-ios-title-2 font-semibold leading-snug">
                      {issue.title}
                    </h3>
                    <p className="mt-2 text-ios-subhead leading-6 text-ios-text-secondary">
                      {issue.excerpt}
                    </p>
                    <div className="mt-3 flex items-center gap-2 text-ios-caption text-ios-text-tertiary">
                      <span className="difficulty-badge">{issue.difficulty}</span>
                      <span>{issue.wordCount} words</span>
                    </div>
                  </article>
                </a>
              ))}
            </div>
          </section>

          <section className="border-t border-ios-separator pt-8">
            <div className="section-label mb-4">About</div>
            <p className="text-ios-subhead leading-6 text-ios-text-secondary">
              Briefing is a daily English reading practice. Five quiet minutes every morning.
            </p>
          </section>
        </aside>
      </section>

      <footer className="border-t border-ios-separator">
        <div className="mx-auto flex max-w-content flex-col items-center gap-4 px-6 py-10 text-center md:flex-row md:justify-between md:px-12">
          <div>
            <div className="footer-brand">Briefing</div>
            <div className="footer-tagline">Daily English Reading, Refined.</div>
          </div>
          <nav className="flex gap-6 text-ios-footnote text-ios-text-tertiary">
            <a className="transition-colors hover:text-ios-accent" href="#">
              Archive
            </a>
            <a className="transition-colors hover:text-ios-accent" href="#">
              Subscribe
            </a>
            <a className="transition-colors hover:text-ios-accent" href="#">
              RSS
            </a>
          </nav>
        </div>
      </footer>
    </main>
  );
}

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
