import { useCallback, useEffect, useState } from "react";
import { Link, Route, Routes, useLocation } from "react-router-dom";
import Header from "./components/Header";
import Connect from "./components/Connect";
import ApplyModal from "./components/ApplyModal";
import HomePage from "./pages/HomePage";
import ProgramsPage from "./pages/ProgramsPage";
import PapersPage from "./pages/PapersPage";
import BlogPage from "./pages/BlogPage";
import SupportPage from "./pages/SupportPage";
import CheckInPage from "./pages/CheckInPage";
import PythonFoundationsPage from "./pages/PythonFoundationsPage";

// Unlisted routes: never linked, kept out of search results, shown without site chrome.
const UNLISTED = new Set(["/check-in"]);
const normalize = (pathname: string) => pathname.replace(/\/$/, "") || "/";

function RouteEffects() {
  const { pathname, hash } = useLocation();
  useEffect(() => {
    // The site-wide preview tag from index.html already covers every page.
    if (
      !UNLISTED.has(normalize(pathname)) ||
      document.querySelector('meta[name="robots"]')
    )
      return;
    const robots = document.createElement("meta");
    robots.name = "robots";
    robots.content = "noindex, nofollow";
    document.head.append(robots);
    return () => robots.remove();
  }, [pathname]);
  useEffect(() => {
    const titles: Record<string, string> = {
      "/": "CIReN",
      "/programs": "Programs",
      "/papers": "Our Papers",
      "/blog": "Blog",
      "/support": "Support Us",
      "/check-in": "Event Check-In",
      "/events/python-foundations": "Python Foundations Workshop",
    };
    document.title = titles[normalize(pathname)] ?? "Page not found";
    if (hash && hash !== "#") {
      const frame = requestAnimationFrame(() => {
        try {
          document
            .getElementById(decodeURIComponent(hash.slice(1)))
            ?.scrollIntoView();
        } catch {
          /* Ignore malformed external hashes. */
        }
      });
      return () => cancelAnimationFrame(frame);
    }
    window.scrollTo(0, 0);
  }, [pathname, hash]);
  return null;
}

export default function App() {
  const [applyOpen, setApplyOpen] = useState(false);
  const openApply = useCallback(() => setApplyOpen(true), []);
  const closeApply = useCallback(() => setApplyOpen(false), []);
  const { pathname } = useLocation();
  if (UNLISTED.has(normalize(pathname))) {
    return (
      <>
        <RouteEffects />
        <main>
          <Routes>
            <Route path="/check-in" element={<CheckInPage />} />
          </Routes>
        </main>
      </>
    );
  }
  return (
    <>
      <RouteEffects />
      <Header onApply={openApply} />
      <main>
        <Routes>
          <Route path="/" element={<HomePage onApply={openApply} />} />
          <Route
            path="/programs"
            element={<ProgramsPage onApply={openApply} />}
          />
          <Route path="/papers" element={<PapersPage />} />
          <Route path="/blog" element={<BlogPage />} />
          <Route path="/support" element={<SupportPage />} />
          <Route
            path="/events/python-foundations"
            element={<PythonFoundationsPage />}
          />
          <Route
            path="*"
            element={
              <section className="max-w-4xl mx-auto px-6 py-24">
                <h1 className="text-4xl font-display mb-6">Page not found</h1>
                <Link className="text-[#046e00] underline" to="/">
                  Return to the home page
                </Link>
              </section>
            }
          />
        </Routes>
      </main>
      <Connect />
      <ApplyModal open={applyOpen} onClose={closeApply} />
    </>
  );
}
