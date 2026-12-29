
import argparse
import json
from pathlib import Path
from datetime import datetime, timezone

OUTPUT_DIR = Path("output/scripts")


def build_script(topic):
    return {
        "topic": topic,
        "channel": "Amazing Facts and Mysteries",
        "format": "YouTube Short",
        "target_duration": "35-55 seconds",
        "status": "DRAFT - RESEARCH REQUIRED",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "research_requirements": [
            "Find at least two independent reliable sources.",
            "Verify every factual claim.",
            "Remove unsupported or uncertain claims."
        ],
        "scenes": [
            {
                "scene": 1,
                "duration": "0-3 seconds",
                "purpose": "Opening hook",
                "narration": f"What makes {topic} so surprising?",
                "visual_direction": "Show a relevant, licensed or original visual."
            },
            {
                "scene": 2,
                "duration": "3-15 seconds",
                "purpose": "Introduce the mystery",
                "narration": "Introduce the most interesting verified detail.",
                "visual_direction": "Show a relevant supporting visual."
            },
            {
                "scene": 3,
                "duration": "15-40 seconds",
                "purpose": "Explain the facts",
                "narration": "Explain the verified facts in simple language.",
                "visual_direction": "Use supporting visuals and readable captions."
            },
            {
                "scene": 4,
                "duration": "40-55 seconds",
                "purpose": "Closing",
                "narration": "End with a memorable takeaway or genuine question.",
                "visual_direction": "Finish with a clean closing frame."
            }
        ],
        "publishing": {
            "enabled": False,
            "approval_required": True,
            "visibility": "private"
        }
    }


def main():
    parser = argparse.ArgumentParser(
        description="Create a YouTube Shorts script draft."
    )
    parser.add_argument("--topic", required=True)
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    script = build_script(args.topic)
    filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".json"
    output_path = OUTPUT_DIR / filename

    output_path.write_text(
        json.dumps(script, indent=2),
        encoding="utf-8"
    )

    print(f"Draft created: {output_path}")
    print("This tool does not research, render, or publish videos.")


if __name__ == "__main__":
    main()
    
