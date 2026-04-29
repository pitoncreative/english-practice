import type { Metadata, Viewport } from "next";
import "./globals.css";
import { BottomNav } from "@/components/BottomNav";

export const metadata: Metadata = {
  title: "English Practice",
  description: "Personal PWA for English language practice.",
  manifest: "/manifest.json",
  applicationName: "English Practice",
  appleWebApp: {
    capable: true,
    statusBarStyle: "black-translucent",
    title: "English Practice",
  },
  icons: {
    icon: [
      { url: "/icon.svg", type: "image/svg+xml" },
      { url: "/favicon.png", type: "image/png", sizes: "32x32" },
    ],
    apple: [{ url: "/apple-touch-icon.png", sizes: "180x180" }],
  },
};

export const viewport: Viewport = {
  themeColor: "#0a0a0a",
  width: "device-width",
  initialScale: 1,
  maximumScale: 1,
  viewportFit: "cover",
  userScalable: false,
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className="dark">
      <body className="bg-background text-white min-h-screen antialiased">
        <main className="mx-auto max-w-xl pb-nav">{children}</main>
        <BottomNav />
      </body>
    </html>
  );
}
