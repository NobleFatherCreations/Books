# Local video tools for the Mac (optional)

Not part of `.mcp.json`, so phone sessions stay fast. Use this only on a Mac with a terminal.

## beambuilder/ffmpeg-mcp-server
An MCP server that lets Claude run ffmpeg operations (trim, concat, subtitles, audio mix) on local files.
1. Inspect it first (project rule): open https://github.com/beambuilder/ffmpeg-mcp-server, read the README and `pyproject.toml`, and confirm it has no telemetry or background daemon.
2. `brew install ffmpeg uv`
3. `git clone https://github.com/beambuilder/ffmpeg-mcp-server ~/tools/ffmpeg-mcp-server`
4. Add it in Claude Code on the Mac, user scope only (never this repo): `claude mcp add ffmpeg --scope user -- uv --directory ~/tools/ffmpeg-mcp-server run <entry-point from its README>`
5. Restart Claude Code and ask: "list your ffmpeg tools".

## Without it
The `video-factory` and `voice-caption-studio` skills already work in the cloud session with plain `ffmpeg`, `edge-tts` and Remotion installed on demand. Finished MP4s stay out of Git; they go to Cloudflare R2 with your go-ahead.
