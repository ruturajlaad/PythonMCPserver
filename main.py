"""
FastMCP quickstart example.

Run from the repository root:
    uv run examples/snippets/servers/fastmcp_quickstart.py
"""

from mcp.server.fastmcp import FastMCP
import os

# Create an MCP server
mcp = FastMCP("AI Sticky Notes", json_response=True)


NOTES_FILE = os.path.join(os.path.dirname(__file__),"ainotes.txt")

def ensure_file():
    if not os.path.exists(NOTES_FILE):
        with open(NOTES_FILE,"w") as f:
            f.write("")


###########################TOOLS##############################3
@mcp.tool()
def add_note(message: str) -> str:
    """
   Append a new note to the sticky note file.

   Args:
    message(str): The note content to be added.

   Returns:
    str: Confirmation message indication the note was saved.
    """

    ensure_file()
    with open(NOTES_FILE,"a") as f:
        f.write(message + "\n")
    return "Note Saved!"

@mcp.tool()
def read_notes():
    """
    Read and return all the notes from the sticky notes file.

    Returns:
        str: All notes as a single string seperated by line breaks.
        If no notes exist, a default message is returned

    """

    ensure_file()
    with open(NOTES_FILE,"r") as f:
        content = f.read().strip()
    return content or "No notes yet!!"


####################Resources############################################3

@mcp.resource("notes://latest")
def get_latest_note() -> str:
    """
    Get the most recently added note from the sticky note file.

    Returns:
        str: The last note entry.If no notes exist,a default message is returned.
    """
    ensure_file()
    with open(NOTES_FILE,"r") as f:
        lines = f.readlines()
    return lines[-1].strip() if lines else "No notes yet!"

@mcp.prompt()
def note_summary_prompt() -> str:
    """
    Generate a prompt asking the AI to summarize all current notes

    Returns:
        str: A prompt string that includes all notes and ask for a summary.
        If no notes exists ,a message will be shown indicating that.
    """
    ensure_file()
    with open(NOTES_FILE,"r") as f:
        content = f.read().strip()
    if not content:
        return " There are no notes yet!"
    return f"Summarize the current notes:{content}"