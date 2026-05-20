import { SectionCard } from "@/components/SectionCard";
import { DemoResponse } from "@/types/demo";


export function TasksPanel({ data }: { data: DemoResponse }) {
  return (
    <SectionCard title="Autonomous Workflow Generation" eyebrow="Step 4">
      <div className="task-grid">
        {data.action_items.map((task) => (
          <article className="task-card" key={task.id}>
            <p className="eyebrow">{task.department}</p>
            <h3>{task.title}</h3>
            <p className="muted">Assignee: {task.assignee}</p>
            <p className="muted">Deadline: {task.deadline}</p>
            <div className="draft-box">{task.draft_artifact}</div>
          </article>
        ))}
      </div>
    </SectionCard>
  );
}

