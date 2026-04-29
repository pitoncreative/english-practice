import * as React from "react";
import { cn } from "@/lib/utils";
import { cva, type VariantProps } from "class-variance-authority";

const buttonVariants = cva(
  "inline-flex items-center justify-center gap-2 font-semibold transition-colors disabled:opacity-50 disabled:pointer-events-none active:scale-[0.98]",
  {
    variants: {
      variant: {
        primary:
          "bg-primary text-white hover:bg-primary-hover",
        secondary:
          "bg-surface text-white border border-border hover:bg-surfaceHover",
        ghost: "bg-transparent text-white hover:bg-surface",
        danger: "bg-danger/15 text-danger hover:bg-danger/25",
        success: "bg-success/15 text-success hover:bg-success/25",
      },
      size: {
        sm: "h-10 px-4 text-sm rounded-xl",
        md: "h-12 px-5 text-base rounded-xl",
        lg: "h-14 px-6 text-base rounded-2xl",
        icon: "h-12 w-12 rounded-xl",
      },
    },
    defaultVariants: {
      variant: "primary",
      size: "md",
    },
  }
);

export interface ButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement>,
    VariantProps<typeof buttonVariants> {}

export const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant, size, ...props }, ref) => (
    <button
      ref={ref}
      className={cn(buttonVariants({ variant, size }), className)}
      {...props}
    />
  )
);
Button.displayName = "Button";
