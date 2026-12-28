import { createFileRoute } from "@tanstack/react-router";
import originalDocument from "../content/family-roots.html?raw";

// The home route ships no og:image, so serve-time hosting can inject the
// project's social preview (explicit og:image or latest screenshot).
export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      { title: "שורשי משפחת קובליו ופוקר" },
      { name: "description", content: "שרה מלכה ואליעזר קובליו · הוריהם והדורות שקדמו להם" },
      { property: "og:title", content: "שורשי משפחת קובליו ופוקר" },
      { property: "og:description", content: "שרה מלכה ואליעזר קובליו · הוריהם והדורות שקדמו להם" },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary" },
    ],
  }),
  server: {
    handlers: {
      GET: () => new Response(originalDocument, {
        headers: { "Content-Type": "text/html; charset=utf-8" },
      }),
    },
  },
  component: Index,
});

// IMPORTANT: Replace this placeholder. See ./README.md for routing conventions.
function Index() {
  return (
    <iframe
      title="שורשי משפחת קובליו ופוקר"
      srcDoc={originalDocument}
      style={{ position: "fixed", inset: 0, width: "100%", height: "100%", border: 0 }}
    />
  );
}
