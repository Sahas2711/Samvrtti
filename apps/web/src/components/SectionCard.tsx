import { PropsWithChildren, ReactNode } from "react";

type Props = PropsWithChildren<{
  title: string;
  eyebrow?: string;
  action?: ReactNode;
}>;

export function SectionCard({ title, eyebrow, action, children }: Props) {
  return (
    <section className="section-card">
      <div className="section-header">
        <div>
          {eyebrow ? <p className="eyebrow">{eyebrow}</p> : null}
          <h2>{title}</h2>
        </div>
        {action}
      </div>
      {children}
    </section>
  );
}
