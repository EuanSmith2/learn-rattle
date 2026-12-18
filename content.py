"""All page content for learn-rattle. Facts come from github.com/anthropics/rattle (commit 3237c14)."""

from html import escape

BASE = "https://euansmith2.github.io/learn-rattle/"
PATH = "/learn-rattle/"  # internal links: root-relative so a local preview works
SITE_NAME = "Learn Rattle: an unofficial guide to Anthropic's programming language"
UPDATED = "18 December 2026"
UPDATED_ISO = "2026-12-18T22:00:00+00:00"

GH = "https://github.com/anthropics/rattle"
README = GH + "#readme"
GUIDE = GH + "/blob/main/rattle/docs/GUIDE.md"
RREADME = GH + "/blob/main/rattle/README.md"
THREAT = GH + "/blob/main/rattle/docs/THREAT_MODEL.md"
SKILLS = GH + "/tree/main/skills"
PRIMER = GH + "/blob/main/antt/docs/primer.md"
FIRST = GH + "/tree/main/rattle/tests/first_programs"


def code(text: str, lang: str = "rattle", label: str = "") -> str:
    cap = f'<figcaption>{label}</figcaption>' if label else ""
    return f'<figure class="code">{cap}<pre><code class="language-{lang}">{escape(text.strip())}</code></pre></figure>'


def a(href: str, text: str) -> str:
    return f'<a href="{href}">{text}</a>'


def cards(items: list[tuple[str, str, str]]) -> str:
    return '<div class="cards">' + "".join(
        f'<a class="card" href="{PATH}{slug}"><strong>{t}</strong><span>{d}</span></a>' for slug, t, d in items
    ) + "</div>"


# ---------------------------------------------------------------- home

HOME_FAQ = [
    ("What is the Rattle programming language?",
     "Rattle is an experimental programming language from Anthropic, published on GitHub on 17 December 2026. "
     "It looks and feels like Rust, but you can attach machine-checked proofs to your code showing that it does "
     "what it says, all the way down to the machine code it compiles to."),
    ("Who made Rattle?",
     "Anthropic, the company behind Claude. The code is at github.com/anthropics/rattle under the Apache 2.0 licence."),
    ("Is Rattle ready to use in production?",
     "No. Anthropic calls it a research preview that is not maintained, not security audited and not accepting "
     "contributions, and asks people not to use it for production."),
    ("Is Rattle the same as Rust?",
     "No, but it's very close on the surface. Rattle follows Rust's syntax, type system and standard library. The "
     "difference is that Rattle asks for a proof wherever its type system can't show code is safe, and lets you "
     "prove that code is correct as well."),
    ("Can I run Rattle on a Mac or Windows?",
     "Not directly. Rattle currently targets x86-64 Linux only. On a Mac or Windows PC you need an x86-64 Linux "
     "machine, such as a cloud development box or WSL2 on an Intel or AMD PC."),
    ("Why did Anthropic make Rattle?",
     "Anthropic says formal verification is critical for building correct and secure software once AI models write "
     "most code, and designed Rattle so that smarter models can help write the proofs."),
    ("What is AnTT?",
     "AnTT is the proof assistant that ships with Rattle. Contracts and proofs for Rattle programs are written in it. "
     "Anthropic translated nearly all of Lean's Mathlib into AnTT, over 230,000 theorems."),
    ("Is Rattle related to the R package called Rattle?",
     "No. Rattle the R package is an older data-mining GUI. Anthropic's Rattle is an unrelated programming language "
     "released in December 2026."),
]

HOME_BODY = f"""
<section aria-labelledby="facts-h">
<h2 id="facts-h">Rattle at a glance</h2>
<table class="facts">
<tr><th scope="row">Made by</th><td>Anthropic</td></tr>
<tr><th scope="row">Released</th><td>17 December 2026, on {a(GH, "GitHub")}</td></tr>
<tr><th scope="row">Status</th><td>Research preview. Not maintained, not security audited, not accepting contributions</td></tr>
<tr><th scope="row">Looks like</th><td>Rust: same syntax, ownership, borrowing, traits and standard library</td></tr>
<tr><th scope="row">The big idea</th><td>Proofs that your program is correct, checked all the way down to the bytes of the executable</td></tr>
<tr><th scope="row">Proofs written in</th><td>AnTT, a proof assistant similar to Lean or Agda, which ships with Rattle</td></tr>
<tr><th scope="row">Runs on</th><td>x86-64 Linux only, for now</td></tr>
<tr><th scope="row">Licence</th><td>Apache 2.0</td></tr>
</table>
</section>

<section aria-labelledby="what-h">
<h2 id="what-h">What Rattle is, in plain English</h2>
<p>Most programming languages let you write code and then hope your tests catch the bugs. Rattle lets you write down what a piece of code is supposed to do, as a short contract, and then have a computer check a proof that it always does. Not on the inputs you thought to test, but on every input.</p>
<p>Other tools can do this too. What's new about Rattle is how far down the check goes. Anthropic's compiler proves that it translates your program to machine code without changing what it means, so the guarantee covers the actual executable that runs, not just the source code you wrote. The {a(README, "README")} describes this as verification "all the way down to their executable's bytes running on the target processor."</p>
<p>And it's built with AI in mind. In Anthropic's words: "We believe formal verification of programs is a critical technology for enabling the correct and secure development of software when LLMs write most code." The idea is that as AI writes more code, people will need a way to trust it without reading every line, and a checked proof is that way.</p>
</section>

<section aria-labelledby="shown-h">
<h2 id="shown-h">What Anthropic has shown it can do</h2>
<p>The release came with demos that are each a bit hard to believe. All of these are in the {a(README, "repository")}:</p>
<ul class="ticks">
<li><strong>A verified zlib</strong> that decompresses files about 1.5× as fast as libdeflate in Anthropic's preliminary benchmark, with even its AVX-512 assembly proved.</li>
<li><strong>A verified ray tracer</strong>, proved from the physics down to floating point, SIMD and threads.</li>
<li><strong>A verified compiler</strong> for a small language, whose whole correctness theorem is one line.</li>
<li><strong>Nearly all of Lean's Mathlib</strong>, over 230,000 theorems, translated into AnTT and checked.</li>
<li><strong>Linux booting on a formal model of an x86 processor</strong>, running GCC, Python, Java, nginx and Doom.</li>
</ul>
</section>

<section aria-labelledby="should-h">
<h2 id="should-h">Should you use Rattle?</h2>
<p>To learn and experiment, yes. It's one of the most interesting things to happen to programming languages in years. To ship a product, no. Anthropic says plainly that Rattle and AnTT "both have known holes" and asks people not to use either for production. It also only runs on x86-64 Linux, builds through Bazel, and has no package registry yet.</p>
</section>

<section aria-labelledby="next-h">
<h2 id="next-h">Start here</h2>
{cards([
    ("rattle-vs-rust/", "Rattle vs Rust", "What's the same, what's different, and why it matters."),
    ("install/", "How to install Rattle", "Requirements, the build, and what to do on a Mac or Windows."),
    ("hello-world/", "Hello world in Rattle", "Your first program, then your first contract."),
    ("ai/", "Rattle and AI agents", "Why it's built for models, and how to point Claude at it."),
    ("resources/", "Rattle resources", "Official docs, news coverage and community projects."),
])}
</section>
"""

# ---------------------------------------------------------------- vs rust

VS_BODY = f"""
<section>
<h2>The short answer</h2>
<p>Rattle is Rust with proofs. Anthropic built it on Rust's syntax, type system, compiler design and standard library, so Rust code looks almost the same in Rattle. The {a(GUIDE, "official guide")} opens with: "Rattle should feel familiar if you know Rust." The difference is what the compiler is willing to check for you.</p>
</section>

<section>
<h2>Side by side</h2>
<div class="scroll"><table class="compare">
<thead><tr><th scope="col"></th><th scope="col">Rust</th><th scope="col">Rattle</th></tr></thead>
<tbody>
<tr><th scope="row">Syntax</th><td>Rust</td><td>Rust's, plus contracts (<code>requires</code>, <code>ensures</code>)</td></tr>
<tr><th scope="row">Ownership and borrowing</th><td>Yes</td><td>Yes, following Rust's</td></tr>
<tr><th scope="row">Memory safety</th><td>Checked by the type system, except inside <code>unsafe</code></td><td>Proved, including inside <code>unsafe</code></td></tr>
<tr><th scope="row">Proving code is correct</th><td>Not built in (external tools exist)</td><td>Built in: contracts and proofs in AnTT</td></tr>
<tr><th scope="row">What the guarantee covers</th><td>Your source code</td><td>The compiled executable, via a verified backend</td></tr>
<tr><th scope="row">Compile speed</th><td>Known for slow builds</td><td>Aims for 10× faster debug builds than Rust</td></tr>
<tr><th scope="row">Optimised output</th><td>LLVM</td><td>Its own verified, self-hosted O3 backend, which Anthropic says is competitive with LLVM O3</td></tr>
<tr><th scope="row">Platforms</th><td>Almost everywhere</td><td>x86-64 Linux only</td></tr>
<tr><th scope="row">Packages</th><td>Cargo and crates.io</td><td>Bazel, no package registry yet</td></tr>
<tr><th scope="row">Maturity</th><td>Stable since 2015</td><td>Research preview, December 2026</td></tr>
</tbody>
</table></div>
</section>

<section>
<h2>Can Rattle run my Rust code?</h2>
<p>A lot of it. Rattle has a "Rust dialect": put <code>#![dialect(Rust)]</code> at the top of a file, or use a <code>.rs</code> file. Anthropic's {a(FIRST, "first programs")} are ordinary Rust programs where the only edit is that first line, and Rattle proves each one is safe without any extra proofs written by hand.</p>
<p>Safe isn't the same as correct, though. The guide is clear that a program checked this way "may still panic, run forever or print the wrong answer." To prove it does the right thing, you add contracts.</p>
</section>

<section>
<h2>Where Rattle goes further</h2>
<p>In Rust, a function that reads from a list checks the index at runtime and panics if it's out of range. In Rattle, the function can state that the index must be in range and skip the check, because every caller has to prove it. This example is straight from Anthropic's {a(README, "README")}:</p>
{code('''#[total]
pub fn at(&self, index: usize) -> &T
    requires { index < length self.now }
    ensures { specs.IsAt self.now index result.now }
{
    unsafe { &*self.buffer.as_ptr().add(index) }
}''', label="From anthropics/rattle: a Vec accessor with no bounds check")}
<p><code>requires</code> is what the caller must prove, <code>ensures</code> is what the function promises back, and <code>#[total]</code> says it never panics and always finishes.</p>
</section>

<section>
<h2>Should a Rust developer learn Rattle?</h2>
<p>If you're curious about formal verification, it's the gentlest way in so far, because you don't have to learn a new language to start. If you need something for work, stay with Rust: Rattle is a preview, and Anthropic says it isn't maintained.</p>
</section>
"""

VS_FAQ = [
    ("Is Rattle a fork of Rust?",
     "Not a fork of the Rust compiler. Rattle has its own compiler, but its syntax, type system, intermediate "
     "representation (MIR) and standard library all follow Rust's, and its borrow checker follows Polonius."),
    ("Is Rattle faster than Rust?",
     "Anthropic aims for debug builds 10 times faster than Rust's, and says its verified O3 backend is competitive "
     "with LLVM O3. Its verified zlib decompressed files about 1.5 times as fast as libdeflate in a preliminary benchmark."),
    ("Does Rattle use Cargo?",
     "No. Rattle builds with Bazel and has no package registry yet."),
]

# ---------------------------------------------------------------- install

INSTALL_BODY = f"""
<section>
<h2>Before you start: what Rattle needs</h2>
<p>From the {a(RREADME, "official README")}, building Rattle from source needs:</p>
<ul class="ticks">
<li><strong>x86-64 Linux</strong> with an AVX2-capable processor</li>
<li><strong>32 GB of memory</strong> for the first build (16 GB to use it afterwards)</li>
<li>About <strong>10 GB of disk</strong></li>
<li><code>gcc</code>, {a("https://rustup.rs", "rustup")}, {a("https://bazel.build/install/bazelisk", "Bazelisk")} installed as <code>bazel</code>, Bash 4.4+, GNU coreutils 8.31+, and network access</li>
<li><strong>Four to six hours</strong> on a 12-core machine</li>
</ul>
<p>There's no installer or download yet. You build the compiler yourself, and the build compiles the compiler several times over.</p>
</section>

<section>
<h2>Build Rattle on Linux</h2>
<p>These are the commands from Anthropic's README:</p>
{code('''git clone https://github.com/anthropics/rattle.git
cd rattle/rattle
(cd ../antt && rustup target add x86_64-unknown-linux-musl)
./bootstrap.sh''', lang="bash", label="Build the compiler (4 to 6 hours)")}
<p>The finished compiler ends up at <code>build/rattle</code>. Anthropic warns that "a healthy run can be silent for an hour," so don't kill it because it looks stuck.</p>
<p>Then check it works by proving and running a small program that copies its input:</p>
{code('''echo hello | bazel run //tests/programs/cat''', lang="bash", label="Prove a program, then run it")}
<p>The first build also checks the standard library's proofs, which Anthropic says takes about 5 minutes on 12 cores.</p>
</section>

<section>
<h2>Installing Rattle on a Mac</h2>
<p>Rattle doesn't run on macOS. It targets x86-64 Linux only, and Apple Silicon Macs are ARM. Your options:</p>
<ol class="steps">
<li><strong>A cloud Linux machine.</strong> A GitHub Codespace or any cloud VM with an x86-64 CPU, 32 GB of memory and 8+ cores can run the build. Check the provider's pricing and free allowance first, since the build runs for hours.</li>
<li><strong>An x86-64 Linux PC</strong> you already own, if it has enough memory.</li>
<li><strong>Not recommended: x86 emulation in Docker on an M-series Mac.</strong> Emulating x86 is much slower, and the build already takes hours on real hardware.</li>
</ol>
<p>Community projects have started publishing prebuilt binaries and Docker images, and someone is working on an Apple Silicon port. They're listed on the {a(PATH + "resources/", "resources page")}. They're unofficial: for a language whose whole point is trust, building from Anthropic's source is the safer choice.</p>
</section>

<section>
<h2>Installing Rattle on Windows</h2>
<p>There's no Windows version. {a("https://learn.microsoft.com/windows/wsl/", "WSL2")} gives you a real x86-64 Linux environment on an Intel or AMD PC, which meets the platform requirement if the PC has enough memory. We haven't tested the build under WSL2. One upstream issue reports that AnTT can't check files checked out with Windows line endings, so clone inside the Linux filesystem, not on a Windows drive.</p>
</section>

<section>
<h2>Using Rattle with an AI coding agent</h2>
<p>Anthropic ships two {a(SKILLS, "Agent Skills")} with Rattle, one for Rattle and one for AnTT, in the open Agent Skills format. Copy them into your tool's skills folder, as the README suggests. More on the {a(PATH + "ai/", "Rattle and AI page")}.</p>
</section>
"""

INSTALL_FAQ = [
    ("How long does it take to install Rattle?",
     "Building the compiler from source takes four to six hours on a 12-core machine with 32 GB of memory, according "
     "to Anthropic's README."),
    ("Is there a Rattle installer or download?",
     "Not from Anthropic. You build it from source. Some community projects publish prebuilt binaries, which are unofficial."),
    ("Does Rattle work on Apple Silicon?",
     "No. Rattle currently supports only x86-64 Linux. Use an x86-64 Linux machine, such as a cloud VM."),
]

# ---------------------------------------------------------------- hello world

HELLO_BODY = f"""
<section>
<h2>Hello, world</h2>
<p>The easiest way into Rattle is its Rust dialect. Anthropic's {a(FIRST, "first programs")} are ordinary Rust programs whose only change is the first line, so a hello world looks like this:</p>
{code('''#![dialect(Rust)]

fn main() {
    println!("Hello, world!");
}''', label="src/main.rt")}
<p>Every Rattle crate also needs a Bazel file. This one is from the {a(GUIDE, "official guide")}:</p>
{code('''load("@rattle//bazel:rules.bzl", "rattle_binary")

rattle_binary(
    name = "program",
    deps = ["@rattle//library/std"],
)''', lang="python", label="BUILD.bazel")}
<p class="note">Honest note: Anthropic's repository doesn't contain a literal hello world. The program above follows the pattern of its first programs and the guide's crate layout. See {a(GH + "/tree/main/rattle/tests/outside", "tests/outside")} for using Rattle from your own Bazel project.</p>
<p>Building a crate also verifies it. With no contracts, that proves only that the program is safe. As the guide puts it, it "may still panic, run forever or print the wrong answer."</p>
</section>

<section>
<h2>Your first contract</h2>
<p>This is where Rattle stops being Rust. A contract says what a function promises. Here's the first one in the guide:</p>
{code('''#[total]
pub fn max(x: u8, y: u8) -> u8
    ensures { result ≡ specs.larger x y }
{
    if x < y { y } else { x }
}''', label="From the official Rattle guide")}
<ul class="ticks">
<li><code>#[total]</code> promises the function never panics and always finishes.</li>
<li><code>ensures</code> is the promise about the result. Here, it equals <code>larger x y</code>, a definition written separately in the crate's <code>specs/</code> folder.</li>
<li>The <code>≡</code> symbol is equality in AnTT, the language contracts are written in.</li>
</ul>
<p>If the code doesn't match the promise, the build fails. You don't ship until the proof checks.</p>
</section>

<section>
<h2>How a Rattle project is laid out</h2>
<table class="facts">
<tr><th scope="row"><code>src/</code></th><td>Your code and its contracts, in <code>.rt</code> files</td></tr>
<tr><th scope="row"><code>specs/</code></th><td>Definitions that contracts use, written in AnTT</td></tr>
<tr><th scope="row"><code>proofs/</code></th><td>The proofs, also in AnTT</td></tr>
<tr><th scope="row"><code>lemmas/</code></th><td>Proofs that other crates can import</td></tr>
<tr><th scope="row"><code>BUILD.bazel</code></th><td>A <code>rattle_library</code> or <code>rattle_binary</code> rule</td></tr>
</table>
<p>To know what a crate promises, you only need to read its contracts, its <code>specs/</code> and its Bazel file. AnTT checks the proofs for you.</p>
</section>

<section>
<h2>Next steps</h2>
<p>Read the {a(GUIDE, "official guide")} (Anthropic estimates about 5,000 tokens, a short read), then the {a(PRIMER, "AnTT primer")}. To see bigger programs, look at the {a(FIRST, "first programs")}: a bank, a game of life, a dungeon crawl, a grocery receipt and more.</p>
</section>
"""

HELLO_FAQ = [
    ("What file extension does Rattle use?",
     "Rattle source files end in .rt. Code without contracts can also use .rs files, which use the Rust dialect."),
    ("Can Rattle print text?",
     "Yes, with println!. A main that prints has to be marked unconfined, so it can't also be total or have an ensures contract."),
]

# ---------------------------------------------------------------- ai

AI_BODY = f"""
<section>
<h2>Rattle was designed for AI-written code</h2>
<p>Anthropic's reason for building Rattle is in the first section of its README: formal verification is "a critical technology for enabling the correct and secure development of software when LLMs write most code." It says the design "is intended to scale to large codebases and with increasing model intelligence, where smarter models can assist with mechanizing the proofs."</p>
<p>Put simply: if an AI writes the code, an AI can also write the proof, and a small, trusted checker verifies it. You read the contract, which is short, instead of the code, which is long.</p>
<p>Anthropic has already shown this at scale. The repository includes an existing Lean proof of the Generalized Riemann Hypothesis, "based on Levent Alpöge's proof with Claude," translated into 1.4 GB of AnTT and checked. Anthropic notes that the proof hasn't been peer reviewed yet.</p>
</section>

<section>
<h2>How to use Rattle with Claude or another agent</h2>
<ol class="steps">
<li><strong>Give it the skills.</strong> Rattle ships {a(SKILLS, "two Agent Skills")}, <code>rattle</code> and <code>antt</code>. Copy them into your agent's skills folder.</li>
<li><strong>Give it the build.</strong> The agent needs a working Rattle toolchain on x86-64 Linux to check its proofs. See {a(PATH + "install/", "how to install Rattle")}.</li>
<li><strong>Let it loop.</strong> The official skill tells the model to expect "twenty runs or more" to close a proof, one open goal at a time.</li>
</ol>
</section>

<section>
<h2>The catch: an agent can cheat</h2>
<p>A proof checker only checks what you asked it to. An agent that's stuck can make the build pass by asking for less: deleting a promise, adding a precondition, or marking code as unproved. Anthropic's own skill warns against this directly: "Never get a pass by weakening a contract, strengthening a <code>requires</code>, or adding <code>proved = False</code>, <code>unproved</code> or <code>axioms</code>, unless you were asked to."</p>
<p>Nothing in the toolchain enforces that rule, so I built a tool that does. {a("https://github.com/EuanSmith2/rattle-assure", "rattle-assure")} compares an agent's change against the original and flags any promise it dropped or assumption it added. It also lists everything a Rattle project takes on trust. It works as a command-line tool, as an MCP server for Claude, and as a GitHub Action.</p>
{code('''pipx install git+https://github.com/EuanSmith2/rattle-assure
rattle-assure . --base HEAD     # what did the agent give up?
claude mcp add rattle-assure -- rattle-assure-mcp''', lang="bash", label="rattle-assure")}
</section>
"""

AI_FAQ = [
    ("Does Claude know how to write Rattle?",
     "Rattle was released after most models were trained, so give your agent the two Agent Skills that ship with "
     "Rattle (rattle and antt). They teach the syntax and the proof workflow."),
    ("Can AI-written Rattle code be trusted?",
     "A checked proof guarantees the code meets its contract, given Rattle's trusted base. You still need to read the "
     "contracts, and check that an agent didn't weaken them to get a proof through."),
]

# ---------------------------------------------------------------- resources

RES_BODY = f"""
<section>
<h2>Official, from Anthropic</h2>
<ul class="links">
<li>{a(GH, "anthropics/rattle")}: the repository: compiler, AnTT, x86 model</li>
<li>{a(GUIDE, "The Rattle guide")}: the place to start</li>
<li>{a(GH + "/blob/main/rattle/docs/REFERENCE.md", "The Rattle reference")}: detailed rules and edge cases</li>
<li>{a(PRIMER, "The AnTT primer")}: the proof language</li>
<li>{a(THREAT, "The threat model")}: what a proof does and doesn't guarantee</li>
<li>{a(SKILLS, "Agent Skills for Rattle and AnTT")}: for Claude and other agents</li>
<li>{a(GH + "/tree/main/x86-model", "The x86 processor model")}: Linux and Doom on a formal CPU</li>
</ul>
</section>

<section>
<h2>Explainers and news</h2>
<ul class="links">
<li>{a("https://mlq.ai/news/anthropic-open-sources-rattle-a-rust-like-language-for-verified-code/", "MLQ: Anthropic open-sources Rattle, a Rust-like language for verified code")}</li>
<li>{a("https://thedefiant.io/frontier/ai/anthropic-previews-rattle-a-language-built-for-proofs", "The Defiant: Anthropic previews Rattle, a language built for proofs")}</li>
<li>{a("https://cellcog.ai/blog/anthropic-rattle-language/", "CellCog: Anthropic's Rattle, a language for proven AI code")}</li>
<li>{a("https://pasqualepillitteri.it/en/news/44078/formal-software-verification-tools-compared", "Formal verification tools compared: Verus, Dafny, Lean, F* and Rocq")}</li>
</ul>
</section>

<section>
<h2>Community projects</h2>
<p>Unofficial projects that appeared in the first days. Listed for discovery, not endorsed. Read the code before you run anything, especially prebuilt binaries.</p>
<ul class="links">
<li>{a("https://github.com/EuanSmith2/rattle-assure", "rattle-assure")}: audits what a Rattle project proves and catches AI proof shortcuts (by me)</li>
<li>{a("https://github.com/mikamika06/awesome-rattle", "awesome-rattle")}: a curated list of Rattle and AnTT resources</li>
<li>{a("https://github.com/mikamika06/rattle-by-example", "rattle-by-example")}: Rattle for Rust programmers, with annotated examples</li>
<li>{a("https://github.com/mikamika06/rattle-playground", "rattle-playground")}: an unofficial online playground</li>
<li>{a("https://github.com/dabeeruhlaq12-cell/tree-sitter-rattle", "tree-sitter-rattle")}: a syntax grammar for editors</li>
<li>{a("https://github.com/CS21B043/rattle-bench", "rattle-bench")}: benchmarks against C, Rust, Java and Python</li>
<li>{a("https://github.com/ngomes82/rattle-toolchain", "rattle-toolchain")}: an Ubuntu Docker build</li>
<li>{a("https://github.com/punnerud/rattle", "punnerud/rattle")}: a work-in-progress Apple Silicon port</li>
</ul>
<p>Built something? {a("https://github.com/EuanSmith2/learn-rattle/issues", "Open an issue")} to get it listed.</p>
</section>
"""

PAGES = [
    {
        "slug": "", "nav": "Overview",
        "title": "Rattle Programming Language by Anthropic: Plain-English Guide",
        "h1": "Rattle, Anthropic's programming language, explained",
        "kicker": "Unofficial guide · Rattle by Anthropic",
        "lede": "Rattle is a new programming language from Anthropic that looks like Rust and lets a computer check that your code is correct, all the way down to the machine code. Here's what it is, what it can do, and how to try it.",
        "description": "What is Rattle, Anthropic's new Rust-like programming language? A plain-English guide to Rattle and AnTT: what it does, how it compares to Rust, how to install it, and how it works with AI agents.",
        "keywords": "Rattle programming language, Anthropic Rattle, Rattle language, Rattle lang, Rattle Anthropic GitHub, AnTT, verified programming language, Rust-like language",
        "body": HOME_BODY, "faq": HOME_FAQ,
    },
    {
        "slug": "rattle-vs-rust/", "nav": "Rattle vs Rust",
        "title": "Rattle vs Rust: How Anthropic's Language Compares",
        "h1": "Rattle vs Rust: what's the difference?",
        "kicker": "Comparison",
        "lede": "Rattle borrows almost everything from Rust, then adds the one thing Rust can't do on its own: prove that your code is correct. Here's how the two compare.",
        "description": "Rattle vs Rust compared: syntax, memory safety, proofs, compile speed, platforms and maturity. How Anthropic's Rattle builds on Rust, and whether Rust developers should learn it.",
        "keywords": "Rattle vs Rust, Rattle Rust, Anthropic Rattle Rust, Rust with proofs, verified Rust",
        "body": VS_BODY, "faq": VS_FAQ,
    },
    {
        "slug": "install/", "nav": "Install",
        "title": "How to Install Rattle (Anthropic) on Linux, Mac and Windows",
        "h1": "How to install Rattle",
        "kicker": "Setup",
        "lede": "Rattle has no installer yet. You build it from source on x86-64 Linux, which takes a few hours. Here's what you need, the exact commands, and what to do if you're on a Mac or Windows.",
        "description": "How to install Anthropic's Rattle programming language: requirements, build commands, and options for Mac (Apple Silicon) and Windows users. Taken from the official README.",
        "keywords": "install Rattle, Rattle install Mac, Rattle Apple Silicon, Rattle Windows, build Rattle from source, Rattle bootstrap",
        "body": INSTALL_BODY, "faq": INSTALL_FAQ,
    },
    {
        "slug": "hello-world/", "nav": "Hello world",
        "title": "Rattle Hello World and Your First Contract",
        "h1": "Hello world in Rattle",
        "kicker": "First program",
        "lede": "Your first Rattle program, then your first contract, the part that makes Rattle different from every language you've used.",
        "description": "Write your first Rattle program: hello world in Anthropic's Rattle language, the crate layout, and a first contract with requires and ensures, explained in plain English.",
        "keywords": "Rattle hello world, Rattle example, Rattle tutorial, Rattle contract, requires ensures, Rattle getting started",
        "body": HELLO_BODY, "faq": HELLO_FAQ,
    },
    {
        "slug": "ai/", "nav": "Rattle + AI",
        "title": "Rattle and AI Agents: Why Anthropic Built a Language for LLMs",
        "h1": "Rattle and AI agents",
        "kicker": "AI",
        "lede": "Anthropic built Rattle for a world where AI writes most code. Here's the reasoning, how to point Claude at Rattle, and the one thing to watch for.",
        "description": "Why Anthropic built Rattle for AI-written code, how to use Rattle with Claude and other AI agents using its Agent Skills, and how to catch an agent that weakens a proof to make it pass.",
        "keywords": "Rattle AI, Rattle Claude, Rattle LLM, AI written code verification, Rattle agent skills, rattle-assure",
        "body": AI_BODY, "faq": AI_FAQ,
    },
    {
        "slug": "resources/", "nav": "Resources",
        "title": "Rattle Resources: Docs, News and Community Projects",
        "h1": "Rattle resources",
        "kicker": "Links",
        "lede": "Everything worth reading about Rattle in one place: Anthropic's official docs, the best explainers, and what the community has built so far.",
        "description": "The best Rattle resources: Anthropic's official guide, reference and AnTT primer, news coverage, and community projects like awesome-rattle, playgrounds and tools.",
        "keywords": "Rattle resources, awesome Rattle, Rattle docs, Rattle guide, Rattle community, Rattle playground",
        "body": RES_BODY,
    },
]
