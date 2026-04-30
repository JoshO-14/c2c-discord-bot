import discord
from discord.ext import commands
import random
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# ─────────────────────────────────────────────
#  Bot setup
# ─────────────────────────────────────────────
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True

bot = commands.Bot(command_prefix="!", intents=intents)


# ─────────────────────────────────────────────
#  1. PING / PONG  (required example)
# ─────────────────────────────────────────────
@bot.command()
async def ping(ctx):
    """Classic ping/pong — checks bot latency."""
    latency_ms = round(bot.latency * 1000)
    await ctx.send(f"🏓 Pong! Latency: **{latency_ms} ms**")


# ─────────────────────────────────────────────
#  2. WORD AUTOCOMPLETE
#     !complete <partial_word>
# ─────────────────────────────────────────────
WORD_LIST = [
    "ability",
    "about",
    "above",
    "absolute",
    "abstract",
    "accident",
    "account",
    "accurate",
    "achieve",
    "across",
    "action",
    "active",
    "actual",
    "adapt",
    "address",
    "adventure",
    "algorithm",
    "alliance",
    "almond",
    "amazing",
    "ambition",
    "analysis",
    "ancient",
    "angle",
    "animate",
    "application",
    "approach",
    "archive",
    "argument",
    "arrange",
    "beautiful",
    "because",
    "before",
    "believe",
    "between",
    "binary",
    "boolean",
    "broken",
    "browser",
    "budget",
    "calculate",
    "capture",
    "career",
    "cascade",
    "character",
    "climate",
    "cluster",
    "command",
    "comment",
    "compile",
    "concept",
    "connect",
    "control",
    "convert",
    "create",
    "database",
    "declare",
    "default",
    "define",
    "deploy",
    "design",
    "develop",
    "digital",
    "discord",
    "display",
    "dragon",
    "dynamic",
    "element",
    "encode",
    "engine",
    "enhance",
    "error",
    "example",
    "execute",
    "export",
    "extend",
    "extract",
    "feature",
    "filter",
    "format",
    "framework",
    "function",
    "galaxy",
    "generate",
    "global",
    "gradient",
    "grammar",
    "handle",
    "hardware",
    "harvest",
    "helpful",
    "hidden",
    "horizon",
    "hybrid",
    "identity",
    "ignore",
    "import",
    "include",
    "index",
    "infinite",
    "input",
    "install",
    "integrate",
    "interface",
    "island",
    "iterate",
    "journey",
    "jungle",
    "keyboard",
    "keyword",
    "knowledge",
    "language",
    "library",
    "linear",
    "listen",
    "logical",
    "machine",
    "manage",
    "mapping",
    "memory",
    "message",
    "method",
    "module",
    "monitor",
    "mountain",
    "multiple",
    "network",
    "neural",
    "nickname",
    "normal",
    "object",
    "optimize",
    "output",
    "overflow",
    "package",
    "parameter",
    "pattern",
    "perform",
    "pipeline",
    "planet",
    "pointer",
    "positive",
    "process",
    "project",
    "python",
    "quantum",
    "query",
    "queue",
    "random",
    "record",
    "reduce",
    "render",
    "repeat",
    "request",
    "require",
    "return",
    "review",
    "runtime",
    "sandbox",
    "server",
    "session",
    "signal",
    "simple",
    "socket",
    "source",
    "static",
    "storage",
    "stream",
    "string",
    "syntax",
    "system",
    "target",
    "template",
    "terminal",
    "token",
    "trigger",
    "tutorial",
    "update",
    "upload",
    "utility",
    "validate",
    "variable",
    "version",
    "virtual",
    "webhook",
    "window",
    "wizard",
    "wrapper",
]


@bot.command()
async def complete(ctx, partial: str = None):
    """
    Autocomplete a word from the built-in word list.
    Usage: !complete <partial>
    """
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
    ("hello", "hi", "hey", "howdy", "sup"): [
        "Hey there! 👋",
        "Hello! How's it going?",
        "Hi! What can I do for you?",
    ],
    ("how are you", "how r u", "how are u"): [
        "Doing great, thanks for asking! 😊",
        "Running smoothly!",
        "All systems go! 🚀",
    ],
    ("bye", "goodbye", "cya", "see ya"): [
        "Bye! Come back soon 👋",
        "Later! 🫡",
        "See you around!",
    ],
    ("thanks", "thank you", "thx", "ty"): [
        "You're welcome! 😄",
        "Happy to help!",
        "Anytime! 🙌",
    ],
    ("what can you do", "help me", "commands"): [
        "Try `!ping`, `!complete`, `!chat`, `!roll`, `!trivia`, or `!joke`! Type `!help` for the full list."
    ],
    ("joke", "tell me a joke", "funny"): [
        "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
        "There are 10 types of people in the world: those who understand binary and those who don't. 😄",
        "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads. 🍫",
    ],
}


def get_chat_reply(message: str) -> str:
    msg = message.lower().strip()
    for triggers, responses in CHAT_RESPONSES.items():
        if msg in triggers or any(t in msg for t in triggers):
            return random.choice(responses)
    return random.choice(
        [
            "Interesting! Tell me more 🤔",
            "I'm not sure I follow — but I'm listening!",
            "Hmm, that's a tricky one. Try `!help` to see what I *can* do.",
            "🤖 Processing… still processing… done. I have no idea what that means.",
        ]
    )


@bot.command()
async def chat(ctx, *, message: str = None):
    """Have a simple conversation with the bot. Usage: !chat <message>"""
    if message is None:
        await ctx.send("💬 Say something! Usage: `!chat <your message>`")
        return
    reply = get_chat_reply(message)
    await ctx.send(reply)


# ─────────────────────────────────────────────
#  4. DICE ROLLER  (!roll [NdN])
# ─────────────────────────────────────────────
@bot.command()
async def roll(ctx, dice: str = "1d6"):
    """
    Roll dice in NdN format.
    Examples: !roll  →  1d6    !roll 2d20    !roll 4d8
    """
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


# ─────────────────────────────────────────────
#  5. TRIVIA  (!trivia)
# ─────────────────────────────────────────────
TRIVIA = [
    {
        "q": "What programming language was Discord's backend originally written in?",
        "a": "python",
        "display": "Python",
    },
    {"q": "How many bits are in a byte?", "a": "8", "display": "8"},
    {
        "q": "What does HTTP stand for?",
        "a": "hypertext transfer protocol",
        "display": "HyperText Transfer Protocol",
    },
    {
        "q": "Which company created the Python programming language?",
        "a": "guido van rossum",
        "display": "Guido van Rossum (person, not company!)",
    },
    {"q": "What year was Discord launched?", "a": "2015", "display": "2015"},
    {
        "q": "What does RAM stand for?",
        "a": "random access memory",
        "display": "Random Access Memory",
    },
    {
        "q": "What is the name of the longest river in the world?",
        "a": "nile",
        "display": "The Nile",
    },
    {"q": "How many planets are in our solar system?", "a": "8", "display": "8"},
    {"q": "What is the chemical symbol for gold?", "a": "au", "display": "Au"},
    {"q": "What is 7 × 8?", "a": "56", "display": "56"},
]

pending_trivia = {}  # channel_id → trivia dict


@bot.command()
async def trivia(ctx):
    """Get a trivia question. Answer within 30 seconds!"""
    q = random.choice(TRIVIA)
    pending_trivia[ctx.channel.id] = q
    await ctx.send(
        f"🧠 **Trivia Time!**\n\n{q['q']}\n\n"
        f"*Type your answer in chat — you have 30 seconds!*"
    )

    def check(m):
        return (
            m.channel == ctx.channel
            and not m.author.bot
            and m.content.lower().strip() == q["a"]
        )

    try:
        msg = await bot.wait_for("message", timeout=30.0, check=check)
        await ctx.send(
            f"🎉 **{msg.author.display_name}** got it! The answer was **{q['display']}**."
        )
    except Exception:
        await ctx.send(f"⏰ Time's up! The answer was **{q['display']}**.")
    finally:
        pending_trivia.pop(ctx.channel.id, None)


# ─────────────────────────────────────────────
#  6. JOKE  (!joke)
# ─────────────────────────────────────────────
JOKES = [
    ("Why don't scientists trust atoms?", "Because they make up everything!"),
    ("Why do programmers prefer dark mode?", "Because light attracts bugs! 🐛"),
    ("What do you call a fish without eyes?", "A fsh."),
    (
        "I told my computer I needed a break.",
        "Now it won't stop sending me Kit-Kat ads.",
    ),
    ("Why did the Python programmer wear glasses?", "Because they couldn't C#!"),
    (
        "How many programmers does it take to change a light bulb?",
        "None — it's a hardware problem.",
    ),
    ("Why did the database admin leave his wife?", "She had too many relations."),
    ("What's a programmer's favorite hangout place?", "The Foo Bar."),
    (
        "Why was the JavaScript developer sad?",
        "Because they didn't Node how to Express themselves.",
    ),
    ("What do you call a bear with no teeth?", "A gummy bear! 🐻"),
]


@bot.command()
async def joke(ctx):
    """Tells a (bad) joke."""
    setup, punchline = random.choice(JOKES)
    await ctx.send(f"😄 {setup}")
    import asyncio

    await asyncio.sleep(1.5)
    await ctx.send(f"👉 {punchline}")


# ─────────────────────────────────────────────
#  EVENTS
# ─────────────────────────────────────────────


@bot.event
async def on_ready():
    print(f"✅  Logged in as {bot.user} (ID: {bot.user.id})")
    print(f"    Serving {len(bot.guilds)} guild(s)")
    await bot.change_presence(activity=discord.Game(name="!help for commands"))


@bot.event
async def on_member_join(member: discord.Member):
    """Greet new members in the system channel (or first text channel)."""
    channel = member.guild.system_channel
    if channel is None:
        channel = next(
            (
                c
                for c in member.guild.text_channels
                if c.permissions_for(member.guild.me).send_messages
            ),
            None,
        )
    if channel:
        greetings = [
            f"🎉 Welcome to **{member.guild.name}**, {member.mention}! Glad you're here!",
            f"👋 Hey {member.mention}, welcome aboard **{member.guild.name}**! Type `!help` to see what I can do.",
            f"🚀 {member.mention} just landed in **{member.guild.name}**! Welcome!",
        ]
        await channel.send(random.choice(greetings))


@bot.event
async def on_message(message: discord.Message):
    # Don't respond to ourselves
    if message.author == bot.user:
        return

    content = message.content.lower()

    # Keyword listener: react to "good bot"
    if "good bot" in content:
        await message.add_reaction("❤️")
        await message.channel.send("Aww, thank you! 🥹")

    # Keyword listener: post a meme-style reply for "i'm bored"
    elif "i'm bored" in content or "im bored" in content:
        options = [
            "Try `!trivia` for a quick brain teaser! 🧠",
            "Roll some dice with `!roll 2d20` — adventure awaits! 🎲",
            "Ask me a riddle with `!chat tell me a joke` 😄",
            "Challenge a friend to a trivia duel! `!trivia`",
        ]
        await message.channel.send(random.choice(options))

    # Process commands AFTER our custom message handling
    await bot.process_commands(message)


# ─────────────────────────────────────────────
#  RUN
# ─────────────────────────────────────────────
if __name__ == "__main__":
    if not TOKEN:
        raise RuntimeError(
            "DISCORD_TOKEN not set. "
            "Create a .env file with DISCORD_TOKEN=your_token_here"
        )
    bot.run(TOKEN)
