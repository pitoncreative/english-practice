import { cn } from "@/lib/utils";

export function ProgressBar({
  value,
  className,
  tone = "primary",
}: {
  value: number;
  className?: string;
  tone?: "primary" | "success" | "danger";
}) {
  const v = Math.max(0, Math.min(100, value));
  const colorClass =
    tone === "success"
      ? "bg-success"
      : tone === "danger"
        ? "bg-danger"
        : "bg-primary";
  return (
    <div className={cn("h-1.5 w-full rounded-full bg-border", className)}>
      <div
        className={cn("h-full rounded-full transition-[width] duration-300", colorClass)}
        style={{ width: `${v}%` }}
      />
    </div>
  );
}
