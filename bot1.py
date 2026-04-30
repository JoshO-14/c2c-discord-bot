import discord
from discord.ext import commands
import random
import os
from dotenv import load_dotenv
 
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
 
intents = discord.Intents.default()
intents.message_content = True
 
bot = commands.Bot(command_prefix="!", intents=intents)
 
# ─────────────────────────────────────────────
#  1. PING / PONG
# ─────────────────────────────────────────────
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
 
@bot.command()
async def ping(ctx):
    """Check bot latency."""
    latency_ms = round(bot.latency * 1000)
    await ctx.send(f"🏓 Pong! Latency: **{latency_ms} ms**")
 
 
# ─────────────────────────────────────────────
#  2. WORD AUTOCOMPLETE  (!complete <partial>)
# ─────────────────────────────────────────────
WORD_LIST = [
    "ability", "about", "above", "absolute", "abstract",
    "accident", "account", "accurate", "achieve", "across",
    "action", "active", "actual", "adapt", "address",
    "adventure", "algorithm", "alliance", "almond", "amazing",
    "ambition", "analysis", "ancient", "angle", "animate",
    "application", "approach", "archive", "argument", "arrange",
    "beautiful", "because", "before", "believe", "between",
    "binary", "boolean", "broken", "browser", "budget",
    "calculate", "capture", "career", "cascade", "character",
    "climate", "cluster", "command", "comment", "compile",
    "concept", "connect", "control", "convert", "create",
    "database", "declare", "default", "define", "deploy",
    "design", "develop", "digital", "discord", "display",
    "dragon", "dynamic", "element", "encode", "engine",
    "enhance", "error", "example", "execute", "export",
    "feature", "filter", "format", "framework", "function",
    "galaxy", "generate", "global", "grammar", "handle",
    "hardware", "harvest", "helpful", "hidden", "horizon",
    "identity", "import", "include", "index", "infinite",
    "input", "install", "integrate", "interface", "iterate",
    "journey", "jungle", "keyboard", "keyword", "knowledge",
    "language", "library", "linear", "listen", "logical",
    "machine", "manage", "mapping", "memory", "message",
    "method", "module", "monitor", "mountain", "multiple",
    "network", "neural", "nickname", "normal", "object",
    "optimize", "output", "overflow", "package", "parameter",
    "pattern", "perform", "pipeline", "planet", "pointer",
    "process", "project", "python", "random", "record",
    "reduce", "render", "repeat", "request", "return",
    "sandbox", "server", "session", "signal", "simple",
    "socket", "source", "static", "storage", "stream",
    "string", "syntax", "system", "target", "template",
    "terminal", "token", "trigger", "update", "upload",
    "utility", "validate", "variable", "version", "virtual",
    "webhook", "window", "wizard", "wrapper",
]
 
@bot.command()
async def complete(ctx, partial: str = None):
    """Autocomplete a word. Usage: !complete <partial>"""
    if partial is None:
        await ctx.send("❓ Usage: `!complete <partial_word>`  e.g. `!complete pyth`")
        return
 
    partial = partial.lower()
    matches = [w for w in WORD_LIST if w.startswith(partial)]
 
    if not matches:
        await ctx.send(f"🔍 No words found starting with **{partial}**.")
    elif len(matches) == 1:
        await ctx.send(f"✅ Only match: **{matches[0]}**")
    else:
        display = ", ".join(f"`{w}`" for w in matches[:10])
        more = f" *(and {len(matches) - 10} more…)*" if len(matches) > 10 else ""
        await ctx.send(f"🔤 Words starting with **{partial}**: {display}{more}")
 
 
# ─────────────────────────────────────────────
#  3. SIMPLE CHATBOT  (!chat <message>)
# ─────────────────────────────────────────────
CHAT_RESPONSES = {
    ("hello", "hi", "hey", "howdy", "sup"):
        ["Hey there! 👋", "Hello! How's it going?", "Hi! What can I do for you?"],
    ("how are you", "how r u", "how are u"):
        ["Doing great, thanks for asking! 😊", "Running smoothly!", "All systems go! 🚀"],
    ("bye", "goodbye", "cya", "see ya"):
        ["Bye! Come back soon 👋", "Later! 🫡", "See you around!"],
    ("thanks", "thank you", "thx", "ty"):
        ["You're welcome! 😄", "Happy to help!", "Anytime! 🙌"],
    ("what can you do", "help me", "commands"):
        ["Try `!ping`, `!complete`, `!chat`, or `!roll`! Type `!help` for the full list."],
    ("joke", "tell me a joke", "funny"):
        ["Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
         "There are 10 types of people in the world: those who understand binary and those who don't.",
         "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads. 🍫"],
}
 
def get_chat_reply(message: str) -> str:
    msg = message.lower().strip()
    for triggers, responses in CHAT_RESPONSES.items():
        if msg in triggers or any(t in msg for t in triggers):
            return random.choice(responses)
    return random.choice([
        "Interesting! Tell me more 🤔",
        "I'm not sure I follow — but I'm listening!",
        "Hmm, try `!help` to see what I can do.",
        "🤖 Processing… still processing… done. I have no idea what that means.",
    ])
 
@bot.command()
async def chat(ctx, *, message: str = None):
    """Have a simple conversation. Usage: !chat <message>"""
    if message is None:
        await ctx.send("💬 Say something! Usage: `!chat <your message>`")
        return
    await ctx.send(get_chat_reply(message))
 
 
# ─────────────────────────────────────────────
#  4. DICE ROLLER  (!roll [NdN])
# ─────────────────────────────────────────────
@bot.command()
async def roll(ctx, dice: str = "1d6"):
    """Roll dice in NdN format. Usage: !roll 2d20"""
    try:
        count_str, sides_str = dice.lower().split("d")
        count = int(count_str) if count_str else 1
        sides = int(sides_str)
        if count < 1 or count > 100 or sides < 2 or sides > 1000:
            raise ValueError
    except (ValueError, AttributeError):
        await ctx.send("⚠️ Please use the format `NdN`, e.g. `!roll 2d20`.")
        return
 
    rolls = [random.randint(1, sides) for _ in range(count)]
    total = sum(rolls)
    roll_str = " + ".join(str(r) for r in rolls) if count > 1 else str(rolls[0])
    emoji = "🎲" * min(count, 5)
    if count == 1:
        await ctx.send(f"{emoji} You rolled a **{total}** (d{sides})!")
    else:
        await ctx.send(f"{emoji} Rolled {count}d{sides}: {roll_str} = **{total}**")
 
 
bot.run(TOKEN)