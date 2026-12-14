import json
from pathlib import Path
from typing import Any

from pydantic import BaseModel

from app.tools.base import ToolContext, execute_tracked_tool


class ArtifactResult(BaseModel):
    content_uri: str
    bytes_written: int


class ReportArtifactTool:
    name = "report_artifact"

    def run(
        self,
        ctx: ToolContext,
        *,
        version: int,
        markdown_content: str,
        json_content: dict[str, Any],
    ) -> ArtifactResult:
        def _exec() -> ArtifactResult:
            out_dir = Path(ctx.settings.artifacts_dir) / str(ctx.run_id)
            out_dir.mkdir(parents=True, exist_ok=True)
            md_path = out_dir / f"report_v{version}.md"
            json_path = out_dir / f"report_v{version}.json"
            md_path.write_text(markdown_content, encoding="utf-8")
            json_bytes = json.dumps(json_content, indent=2, default=str).encode("utf-8")
            json_path.write_bytes(json_bytes)
            total_bytes = len(markdown_content.encode("utf-8")) + len(json_bytes)
            return ArtifactResult(
                content_uri=str(md_path.resolve()),
                bytes_written=total_bytes,
            )

        res: ArtifactResult = execute_tracked_tool(
            ctx,
            self.name,
            {"run_id": str(ctx.run_id), "version": version},
            _exec,
        )
        return res
