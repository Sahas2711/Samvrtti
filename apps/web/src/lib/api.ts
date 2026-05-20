import { API_BASE_URL } from "@/lib/config";
import { DemoResponse } from "@/types/demo";

export async function runDemo(useCachedExtraction = false): Promise<DemoResponse> {
  const response = await fetch(`${API_BASE_URL}/api/v1/orchestrate/demo-run`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      document_id: "doc_rbi_2026_67_fmrd_45",
      use_cached_extraction: useCachedExtraction
    }),
    cache: "no-store"
  });

  if (!response.ok) {
    throw new Error(`Demo run failed with status ${response.status}`);
  }

  return (await response.json()) as DemoResponse;
}

