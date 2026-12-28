import * as React from "react";
import { cn } from "@/lib/utils";

export interface ScrimCardProps extends React.HTMLAttributes<HTMLDivElement> {
  src: string;
  alt: string;
  eyebrow?: string;
  title: string;
  caption?: string;
  /** Choose "bottom" (keeps upper-third face unobstructed) or "left" for horizontal hero crops. */
  scrim?: "bottom" | "left";
  /** Object-position default keeps eyes near the upper third. */
  imagePosition?: string;
}

function ScrimCard({
  src,
  alt,
  eyebrow,
  title,
  caption,
  scrim = "bottom",
  imagePosition = "center 20%",
  className,
  children,
  ...props
}: ScrimCardProps) {
  return (
    <div
      data-slot="scrim-card"
      className={cn(
        "relative overflow-hidden rounded-none bg-[#08080A] text-[#FAFAFA]",
        "border border-[var(--kig-line-subtle)]",
        className
      )}
      {...props}
    >
      <img
        src={src}
        alt={alt}
        style={{ objectPosition: imagePosition }}
        className="block h-full w-full object-cover"
      />
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        style={{
          background:
            scrim === "left"
              ? "linear-gradient(90deg, rgba(8,8,10,0.86) 0%, rgba(8,8,10,0.52) 42%, rgba(8,8,10,0) 72%)"
              : "linear-gradient(180deg, rgba(8,8,10,0) 52%, rgba(8,8,10,0.68) 76%, rgba(8,8,10,0.88) 100%)",
        }}
      />
      <div
        className={cn(
          "absolute inset-0 flex p-6",
          scrim === "left"
            ? "flex-col justify-center max-w-[60%]"
            : "flex-col justify-end"
        )}
      >
        {eyebrow && (
          <p className="text-xs font-medium uppercase tracking-[var(--kig-tracking-label,0.12em)] text-[#FF6FA5]">
            {eyebrow}
          </p>
        )}
        <div className="mt-1.5 text-xl font-bold leading-snug text-[#FAFAFA]">
          {title}
        </div>
        {caption && (
          <p className="mt-1.5 text-sm leading-relaxed text-[#E4E4E9]">
            {caption}
          </p>
        )}
        {children && <div className="mt-4">{children}</div>}
      </div>
    </div>
  );
}

export { ScrimCard };
