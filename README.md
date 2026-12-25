<div align="center">

<table>
  <tr>
    <td valign="middle" align="left">
      <h1>Shaik Zeeshaan Suhail</h1>
      <p>
        I'm a third-year Computer Science student (AI &amp; ML) at SRM University AP. I like building systems that have to hold up: concurrent backends, secure web apps, and LLM agents whose results I can measure.
      </p>
      <p>
        Right now I'm building <a href="https://github.com/Zeeshaan-23/Sec-Review-Harness">Sec-Review-Harness</a>, an LLM agent that reviews web apps for security bugs, along with the benchmark that scores it. Before that I built <a href="https://github.com/Zeeshaan-23/CrawlSync">CrawlSync</a>, a concurrent web crawler in Go that can pick up where it left off after a crash.
      </p>
      <p>
        This year I also did two remote internships, working on an e-signature backend in Django and booking and admin products in Next.js.
      </p>
      <p>
        <a href="https://www.linkedin.com/in/zeeshaan-suhail"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
        <a href="mailto:zeeshaansuhail23@gmail.com"><img src="https://img.shields.io/badge/Gmail-D14836?style=flat-square&logo=gmail&logoColor=white" alt="Gmail" /></a>
      </p>
    </td>
    <td valign="middle" align="center">
      <img src="koi/koi.gif" width="256" alt="A pixel-art koi drawn from my GitHub activity" />
      <br/>
      <sub>My koi. Redrawn every night from my public GitHub activity.</sub>
    </td>
  </tr>
</table>

</div>

## What I'm working on

### [Sec-Review-Harness](https://github.com/Zeeshaan-23/Sec-Review-Harness) (in progress)

An LLM security-review agent written from scratch in Python, without an agent framework, and a benchmark that measures how well it does.

- The agent explores a codebase with read-only, sandboxed tools. A verifier checks every bug it reports against the real source and drops the ones it can't confirm.
- The benchmark scores precision, recall, made-up findings, cost and speed over repeated trials, on practice apps with bugs I planted.
- Early result on the first practice app: a plain prompt with the whole app in it found 2 to 4 of 12 bugs. The same prompt, run one file at a time, found 10 or 11.

`Python` `Pydantic` `Gemini` `Groq` `Semgrep` `pytest`

### [CrawlSync](https://github.com/Zeeshaan-23/CrawlSync)

A concurrent web crawler in Go with a command line, a REST API and a live dashboard.

- Eight workers ran 5.6 times faster than one on a local 37-page test site.
- It saves checkpoints as it goes, so a stopped or crashed crawl resumes without downloading finished pages again.
- It follows robots.txt, limits its request rate per host, and blocks requests to private networks (SSRF).
- Go's race detector and an end-to-end crawl run in CI on every push to main.

`Go` `net/http` `Python` `Chart.js` `GitHub Actions`

## More projects

| Project | What it is |
| --- | --- |
| [CatalogUpdate AI](https://github.com/Zeeshaan-23/Gen-AI_Final) | Edits furniture catalog photos from a text prompt, using Stable Diffusion, ControlNet and CLIPSeg, with a small LSTM that writes the product specs. |
| [eSign Platform](https://github.com/Zeeshaan-23/esign-platform) | Django REST backend for sending and signing documents, with serial and parallel signing, background emails and an audit trail. |
| [UniMeet](https://github.com/Zeeshaan-23/UniMeet) | Team project: a MERN app for booking faculty appointments. |
| [Hospital Management](https://github.com/Zeeshaan-23/DBMS-Hospital-Management) | Team project: a MySQL database design for hospital operations, normalized to 3NF. |

## What I work with

<div align="center">
<img src="https://skillicons.dev/icons?i=python,go,js,ts,java,c,cpp,react,nextjs,tailwind,vite,django,fastapi,nodejs,express,pytorch,postgres,mysql,mongodb,sqlite,redis,docker,githubactions,git,linux,postman&perline=13" alt="Python, Go, JavaScript, TypeScript, Java, C, C++, React, Next.js, Tailwind CSS, Vite, Django, FastAPI, Node.js, Express, PyTorch, PostgreSQL, MySQL, MongoDB, SQLite, Redis, Docker, GitHub Actions, Git, Linux, Postman" />
</div>

- **AI and LLMs:** tool calling, agent loops, structured outputs, LLM evaluation, PyTorch, Hugging Face, Gemini and Groq APIs
- **Backend:** Django REST Framework, FastAPI, Express, Go `net/http`, Celery, REST API design, JWT authentication
- **Security:** SSRF defences, rate limiting, Content Security Policy, code auditing, Semgrep, Nmap, Wireshark
- **Testing:** pytest, Go tests with the race detector, end-to-end tests, CI with GitHub Actions

## My GitHub in numbers

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="metrics/metrics-dark.svg" />
    <img src="metrics/metrics-light.svg" width="100%" alt="My total GitHub contributions in the last year and my commits by language" />
  </picture>
  <br/>
  <sub>Updated every night from my public repositories.</sub>
</div>
