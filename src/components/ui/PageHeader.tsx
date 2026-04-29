import * as React from "react";
import Link from "next/link";
import { ChevronLeft } from "lucide-react";

export function PageHeader({
  title,
  subtitle,
  back,
  right,
}: {
  title: string;
  subtitle?: string;
  back?: string;
  right?: React.ReactNode;
}) {
  return (
    <header className="px-5 pt-6 pb-3 flex items-start gap-3">
      {back && (
        <Link
          href={back}
          className="-ml-2 mt-1 p-2 rounded-full text-muted hover:text-white hover:bg-surface"
          aria-label="Back"
        >
          <ChevronLeft size={22} />
        </Link>
      )}
      <div className="flex-1 min-w-0">
        <h1 className="text-2xl font-bold tracking-tight truncate">{title}</h1>
        {subtitle && (
          <p className="text-sm text-muted mt-0.5 truncate">{subtitle}</p>
        )}
      </div>
      {right && <div className="flex items-center">{right}</div>}
    </header>
  );
}
