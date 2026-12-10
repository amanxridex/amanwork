// Scene four's measured geometry — every number read off the supplied
// reference (section 4 image.jpg, 1600x900), which is the source of truth.
// The card sprites and the environment plate are cut from that image by
// tools/extract_s4.py; this module records where each piece goes back.
//
// Coordinates are reference-frame pixels. fitCover() maps the frame onto the
// viewport the way the plate shader does (cover: fill, centre-anchored), so
// the DOM cards and the canvas can never drift apart.

export const FRAME = [1600, 900];

export const CARDS = [
  {
    id: 'p01_timeless',
    kicker: '02 // SELECTED PRODUCT BUILD',
    title: "Women's IP Alliance (WIPA)",
    url: 'https://womensipalliance.com',
    summary: 'Independently architected and developed a full-stack digital platform for an international intellectual-property legal community.',
    bullets: [
      'Built member profiles & directory, community feed, and structured discussion forums.',
      'Engineered real-time direct messaging, networking groups, mentorship & professional hubs.',
      'Shipped job board, events calendar, webinar centre, resource library, and mobile access.',
    ],
    tags: ['Full-Stack Architecture', 'Real-Time DM', 'SaaS Community', 'Next.js', 'Node.js'],
    box: [213, 72, 384, 273], depth: 0.45,
    tint: [0.309, 0.334, 0.382],
  },
  {
    id: 'p02_game',
    kicker: '03 // LEGAL AI WORKSPACE',
    title: 'SallyIP',
    url: 'https://sallyip.com',
    summary: 'AI-powered legal-tech product built as a specialist AI workspace for intellectual property professionals rather than a generic chatbot.',
    bullets: [
      'Designed product experience and underlying workflows for AI-assisted IP research and legal tasks.',
      'Engineered a verification-first approach tailored to domain-specific legal and IP rigor.',
      'Architected full-stack LLM orchestration, retrieval grounding, and responsive workspace UI.',
    ],
    tags: ['Legal AI', 'Verification-First', 'LLM Workflows', 'RAG', 'TypeScript'],
    box: [63, 251, 428, 269], depth: 0.25,
    tint: [0.249, 0.267, 0.295],
  },
  {
    id: 'p03_build',
    kicker: '01 // FLAGSHIP IP SEARCH',
    title: 'PatentMind — 820M+ IP Records',
    summary: 'Large-scale patent and trademark intelligence search platform covering 820M+ patent, trademark, and copyright records across 82+ countries.',
    bullets: [
      'Built unified application and search experience making cross-jurisdictional IP data discoverable.',
      'Engineered data-intensive search architecture designed for massive multi-jurisdiction IP datasets.',
      'Combined hybrid retrieval, metadata filtering, and responsive interface engineering.',
    ],
    tags: ['820M+ Records', '82+ Countries', 'Hybrid Search', 'Elasticsearch', 'Vector Retrieval'],
    box: [566, 41, 471, 288], depth: 0.6,
    tint: [0.414, 0.291, 0.291],
  },
  {
    id: 'p04_driven',
    kicker: '04 // AGENTIC RAG ARCHITECTURE',
    title: 'Production RAG & Multi-Agent Systems',
    summary: 'Hybrid BM25 and dense-retrieval pipelines with cross-encoder re-ranking and LangGraph multi-agent research workflows.',
    bullets: [
      'Built planner / retriever / critic / formatter agent workflows with human-in-the-loop checkpoints.',
      'Improved retrieval grounding and reduced hallucinations by ~40% through chunking, metadata filtering & re-ranking.',
      'Added automated evaluation pipelines for faithfulness, context recall, and groundedness via LangSmith.',
    ],
    tags: ['LlamaIndex', 'Pinecone', 'LangGraph', 'FastAPI', 'LangSmith'],
    box: [998, 95, 460, 377], depth: 0.45,
    tint: [0.322, 0.278, 0.261],
  },
  {
    id: 'p05_ideas',
    kicker: '05 // ASYNC SAAS PLATFORM',
    title: 'Social Daddy AI Platform',
    summary: 'AI-enabled social automation SaaS with caption generation, scheduling automation, and analytics engineered for burst workloads.',
    bullets: [
      'Designed asynchronous queue processing with Redis and BullMQ for 1,000+ managed accounts.',
      'Built OpenAI-powered content generation pipelines, scheduling engine, and analytics dashboard.',
      'Owned end-to-end backend, React frontend, queue resilience, and production iteration.',
    ],
    tags: ['Node.js', 'React', 'OpenAI', 'Redis', 'BullMQ'],
    box: [394, 358, 232, 198], depth: 0.8,
    tint: [0.39, 0.303, 0.234],
  },
  {
    id: 'p06_sound',
    kicker: '06 // INFERENCE OPTIMIZATION',
    title: 'Multi-Model Router (-35% Spend)',
    summary: 'Dynamic model routing across GPT-4o, Claude 3.5, and Llama 3 to balance latency, cost, and response quality.',
    bullets: [
      'Reduced inference spend by 35% while maintaining strict response-quality targets.',
      'Combined frontier APIs (OpenAI, Anthropic) with self-hosted Llama 3 endpoints.',
      'Integrated continuous evaluation and telemetry across routed model paths.',
    ],
    tags: ['Model Routing', 'GPT-4o', 'Claude 3.5', 'Llama 3', '-35% Cost'],
    box: [568, 364, 173, 203], depth: 0.9,
    tint: [0.336, 0.324, 0.333],
  },
  {
    id: 'p07_food',
    kicker: '07 // MODEL ENGINEERING',
    title: 'QLoRA Fine-Tuning & vLLM Serving',
    summary: 'Domain-specific Llama 3 8B fine-tuning using 4-bit QLoRA / PEFT and high-throughput serving via vLLM on AWS.',
    bullets: [
      'Fine-tuned Llama 3 8B with QLoRA and 4-bit quantization on domain-specific corpora.',
      'Served fine-tuned weights through vLLM on AWS with production evaluation pipelines.',
      'Evaluated faithfulness, relevance, and groundedness against baseline prompts.',
    ],
    tags: ['QLoRA', 'LoRA', 'PEFT', 'vLLM', 'Llama 3 8B', 'AWS'],
    box: [698, 366, 211, 204], depth: 1.0,
    tint: [0.336, 0.243, 0.217],
  },
  {
    id: 'p08_travel',
    kicker: '08 // HIGH-CONCURRENCY BACKEND',
    title: 'Nexus Ticketing & Real-Time Bidding',
    summary: 'High-concurrency ticketing backend and sub-100ms real-time bidding workflows engineered for reliability under peak load.',
    bullets: [
      'Designed Nexus ticketing backend with PostgreSQL, Firebase, connection pooling, and read-replica strategy.',
      'Built real-time bidding and ticketing workflows using WebSockets and Redis Pub/Sub with sub-100ms latency.',
      'Architected event-driven microservices and CQRS patterns for high-throughput concurrency.',
    ],
    tags: ['PostgreSQL', 'Firebase', 'WebSockets', 'Redis Pub/Sub', 'Sub-100ms'],
    box: [844, 370, 195, 206], depth: 0.9,
    tint: [0.26, 0.32, 0.366],
  },
  {
    id: 'p09_space',
    kicker: '09 // CLOUD & OBSERVABILITY',
    title: 'AWS Production & Telemetry Stack',
    summary: 'Production cloud deployment, CI/CD automation, and full-stack LLM + systems observability across AWS and Cloudflare.',
    bullets: [
      'Deployed containerized services on AWS Lambda and ECS with Docker, Kubernetes, Nginx, and GitHub Actions.',
      'Implemented OpenTelemetry tracing, Prometheus, Grafana, ELK, and Sentry monitoring.',
      'Built automated LLM evaluation and tracing with LangSmith and Arize Phoenix.',
    ],
    tags: ['AWS ECS / Lambda', 'Cloudflare', 'Docker', 'OpenTelemetry', 'Arize Phoenix'],
    box: [988, 364, 231, 208], depth: 0.8,
    tint: [0.336, 0.283, 0.269],
  },
  {
    id: 'p10_play',
    kicker: '10 // CLIENT PRODUCT SUITE',
    title: 'Semantic Property Search & 15+ Apps',
    summary: '15+ production web applications delivered across e-commerce, healthcare, real estate, and entertainment (2021–2023).',
    bullets: [
      'Built AI-assisted semantic property search using vector embeddings and LLM customer-facing assistants.',
      'Delivered end-to-end web apps across React, Next.js, Vue.js, Node.js, Python, and Java.',
      'Established Docker, Nginx reverse proxies, and automated blue-green release workflows.',
    ],
    tags: ['Vector Embeddings', 'LLM Assistants', '15+ Production Apps', 'Blue-Green CI/CD'],
    box: [1181, 251, 355, 242], depth: 0.3,
    tint: [0.448, 0.305, 0.235],
  },
  {
    id: 'p11_cleaner',
    kicker: '11 // TECHNICAL EXPERTISE',
    title: '8-Domain Engineering Matrix',
    summary: 'Hands-on architecture across AI & LLM Engineering, Model Engineering, Search & Retrieval, Backend, Frontend, Data, Cloud, and Observability.',
    bullets: [
      'AI & Search: LlamaIndex, LangChain, LangGraph, MCP, Pinecone, Weaviate, Milvus, pgvector, FAISS, Elasticsearch.',
      'Backend & Frontend: Python, Java, JS/TS, FastAPI, NestJS, GraphQL, gRPC, React, Next.js, Tailwind CSS, Vue.js.',
      'Data & Cloud: PostgreSQL, MySQL, MongoDB, DynamoDB, Redis, BullMQ, Kafka, AWS, Cloudflare, Docker, K8s.',
    ],
    tags: ['Python', 'Java', 'TypeScript', 'FastAPI', 'NestJS', 'Kafka', 'Kubernetes'],
    box: [118, 467, 345, 243], depth: 0.1,
    tint: [0.311, 0.339, 0.263],
  },
  {
    id: 'p12_steps',
    kicker: '12 // EDUCATION & CERTIFICATIONS',
    title: 'B.Tech CSE & Credentials',
    summary: 'Computer Science & Engineering foundation paired with specialized certifications in LLM fine-tuning, LangChain, and AWS Cloud.',
    bullets: [
      'B.Tech, Computer Science & Engineering (2020 – 2024).',
      'Hugging Face — Fine-tuning LLMs (PEFT / LoRA) (2024) & DeepLearning.AI — LangChain for LLM App Dev (2024).',
      'AWS Certified Cloud Practitioner (2023) & DeepLearning.AI — Building Systems with the ChatGPT API (2023).',
    ],
    tags: ['B.Tech CSE', 'AWS Certified', 'Hugging Face PEFT', 'DeepLearning.AI'],
    box: [1139, 478, 325, 234], depth: 0.1,
    tint: [0.31, 0.317, 0.302],
  },
];

// the central figure: crop box in frame px (his lighting is baked in)
export const PERSON = { x: 718, y: 483, w: 160, h: 335 };

// the floor's lit ellipses (centre x, centre y, rx, ry) and the overhead ring,
// used by the live glints the canvas draws over the baked plate
export const FLOOR_OUT = [798, 735, 372, 80];
export const FLOOR_IN = [798, 741, 240, 57];
export const RING = [802, 34, 392, 148];

/** Cover-fit the reference frame onto a viewport. */
export function fitCover(w, h) {
  const s = Math.max(w / FRAME[0], h / FRAME[1]);
  return { s, ox: (w - FRAME[0] * s) / 2, oy: (h - FRAME[1] * s) / 2 };
}

// --------------------------------------------------------------------------
// Portrait is a recomposition, not a crop: cover-fitting a 16:9 amphitheatre
// to a phone leaves only the centre quarter on screen. The plate still cover-
// fits (floor, circle and haze survive centred), and a curated set of cards
// restacks into a column that keeps the reference hierarchy: hero screen up
// top, the small row over the figure, the two green closers at his feet.
// Entries: card index -> centre x/y (viewport fractions), width (vw fraction).
// --------------------------------------------------------------------------
export const PORTRAIT = new Map([
  [2, { cx: 0.50, cy: 0.235, w: 0.80 }],   // build
  [0, { cx: 0.235, cy: 0.385, w: 0.50 }],  // timeless
  [3, { cx: 0.77, cy: 0.39, w: 0.48 }],    // driven
  [6, { cx: 0.325, cy: 0.53, w: 0.29 }],   // food
  [7, { cx: 0.675, cy: 0.53, w: 0.29 }],   // travel
  [10, { cx: 0.20, cy: 0.815, w: 0.48 }],  // cleaner
  [11, { cx: 0.80, cy: 0.815, w: 0.48 }],  // steps
]);
