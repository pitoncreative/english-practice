"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { BookOpenCheck, Layers, MessagesSquare, LineChart } from "lucide-react";
import { cn } from "@/lib/utils";

const tabs = [
  { href: "/quizzes", label: "Quizzes", icon: BookOpenCheck },
  { href: "/flashcards", label: "Cards", icon: Layers },
  { href: "/dialogues", label: "Dialogues", icon: MessagesSquare },
  { href: "/progress", label: "Progress", icon: LineChart },
] as const;

export function BottomNav() {
  const pathname = usePathname();

  return (
    <nav
      className="fixed bottom-0 inset-x-0 z-50 border-t border-border bg-background/95 backdrop-blur-md"
      style={{ paddingBottom: "env(safe-area-inset-bottom)" }}
    >
      <div className="mx-auto max-w-xl flex justify-around items-stretch h-[68px]">
        {tabs.map((tab) => {
          const active =
            pathname === tab.href || pathname.startsWith(tab.href + "/");
          const Icon = tab.icon;
          return (
            <Link
              key={tab.href}
              href={tab.href}
              className={cn(
                "flex flex-col items-center justify-center flex-1 gap-1 transition-colors",
                active ? "text-primary" : "text-muted hover:text-white"
              )}
            >
              <Icon size={24} strokeWidth={active ? 2.4 : 1.8} />
              <span
                className={cn(
                  "text-[11px] font-medium tracking-tight",
                  active && "font-semibold"
                )}
              >
                {tab.label}
              </span>
            </Link>
          );
        })}
      </div>
    </nav>
  );
}
