<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=24&duration=3200&pause=900&color=6E7BF2&center=true&vCenter=true&width=760&lines=AI+Engineer+%E2%80%A2+Multi-Agent+Systems;Document+Intelligence+%C2%B7+LLM+Evaluation+%C2%B7+RAG;From+research+to+production+%E2%80%94+I+ship+the+hard+parts" alt="AI Engineer, multi-agent systems, document intelligence, LLM evaluation, RAG" />

## Dr. Santosh Todkar

**I build AI systems that replace manual enterprise workflows — from document intelligence to conversational analytics.**

<a href="https://www.linkedin.com/in/santosh-sadashiv-todkar/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
<a href="mailto:todkarsant@gmail.com"><img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
<a href="https://scholar.google.com/citations?hl=en&user=YLQtVPYAAAAJ"><img src="https://img.shields.io/badge/Google_Scholar-400+_Citations-4285F4?style=for-the-badge&logo=googlescholar&logoColor=white" alt="Google Scholar" /></a>
<img src="https://img.shields.io/badge/Bangalore,_India-34A853?style=for-the-badge&logo=googlemaps&logoColor=white" alt="Bangalore, India" />

</div>

---

## About

AI Engineer in Bangalore, shipping production agentic AI end to end: multi-agent orchestration, document intelligence pipelines, LLM evaluation platforms, and enterprise RAG — with observability and guardrails built in from day one.

**2 enterprise AI systems in production** · **7-agent orchestration framework** · **6-stage document extraction pipeline** · **400+ research citations**

Currently researching **[evidence-to-action reliability in AI agents](https://github.com/todkarsant/AI-Agent-Evidence-to-Action-Reliability)** — measuring whether agents that reason correctly also act correctly.

---

## Open source contribution

<!-- AUTO:OSS:START -->

*Production bugs in AI infrastructure — LLM gateways, observability pipelines, model serving, and GPU compute — across codebases I ramp on in days, not weeks.*

**37 contributions** across **24 repos** · **6 merged** · **1 approved**

<h4>Model serving & document intelligence · 9/37</h4>

| Project | Fix | Type/Description | Status |
| :-- | :-- | :--: | :--: |
| <img src="https://img.shields.io/badge/-AMD-ED1C24?logo=amd&logoColor=white" height="24"> **[rocm-libraries](https://github.com/ROCm/rocm-libraries)** `★ 470` | [hipDNN Python bindings missing Graph lifecycle APIs](https://github.com/ROCm/rocm-libraries/pull/15453) | [`API bindings`](case-studies/amd-rocm-hipdnn-python-bindings.md) | ![merged](https://img.shields.io/badge/merged-2ea44f?style=flat-square) |
| <img src="https://img.shields.io/badge/-Docling-1A1A2E?logo=python&logoColor=white" height="24"> **[docling](https://github.com/docling-project/docling)** `★ 70k` | [Non-Unicode .msg files crashed the email parser](https://github.com/docling-project/docling/pull/5439) | [`crash fix`](case-studies/docling-unicode-msg-crash.md) | ![merged](https://img.shields.io/badge/merged-2ea44f?style=flat-square) |
| <img src="https://img.shields.io/badge/-Qualcomm-3253DC?logo=qualcomm&logoColor=white" height="24"> **[aimet](https://github.com/qualcomm/aimet)** `★ 2.7k` | [ONNX export assigned encodings out of order on non-topological graphs](https://github.com/qualcomm/aimet/pull/4153) | [`bug fix`](case-studies/qualcomm-aimet-onnx-encoding-order.md) | ![merged](https://img.shields.io/badge/merged-2ea44f?style=flat-square) |
| <img src="https://img.shields.io/badge/-Qualcomm-3253DC?logo=qualcomm&logoColor=white" height="24"> **[ai-hub-models](https://github.com/qualcomm/ai-hub-models)** `★ 1.3k` | [CLI commands lacked machine-readable output](https://github.com/qualcomm/ai-hub-models/pull/377) | [`feature`](case-studies/qualcomm-ai-hub-json-cli.md) | ![merged](https://img.shields.io/badge/merged-2ea44f?style=flat-square) |
| <img src="https://img.shields.io/badge/-Docling-1A1A2E?logo=python&logoColor=white" height="24"> **[docling-serve](https://github.com/docling-project/docling-serve)** `★ 1.9k` | [Fallback filename suffix and version response typo](https://github.com/docling-project/docling-serve/pull/789) | [`bug fix`](case-studies/docling-serve-filename-suffix-version.md) | ![merged](https://img.shields.io/badge/merged-2ea44f?style=flat-square) |
| <img src="https://img.shields.io/badge/-Docling-1A1A2E?logo=python&logoColor=white" height="24"> **[docling-serve](https://github.com/docling-project/docling-serve)** `★ 1.9k` | [Scratch dir cleanup condition inverted — leaked temp dirs](https://github.com/docling-project/docling-serve/pull/790) | [`bug fix`](case-studies/docling-serve-scratch-dir-cleanup.md) | ![merged](https://img.shields.io/badge/merged-2ea44f?style=flat-square) |
| <img src="https://img.shields.io/badge/-Docling-1A1A2E?logo=python&logoColor=white" height="24"> **[docling](https://github.com/docling-project/docling)** `★ 70k` | [Streaming VLM requests missing usage data â€” stream_options not sent](https://github.com/docling-project/docling/pull/5736) | `bug fix` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-Docling-1A1A2E?logo=python&logoColor=white" height="24"> **[docling-jobkit](https://github.com/docling-project/docling-jobkit)** `★ â€”` | [PLACEHOLDER mode still embedded full image data in JSON output](https://github.com/docling-project/docling-jobkit/pull/297) | `bug fix` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-Apple-000000?logo=apple&logoColor=white" height="24"> **[coreai-models](https://github.com/apple/coreai-models)** `★ 2.4k` | [Gemma 4 docs missing minimum RAM per device](https://github.com/apple/coreai-models/pull/561) | `docs` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |

<h4>AWS AI Agents · 2/37</h4>

| Project | Fix | Type/Description | Status |
| :-- | :-- | :--: | :--: |
| <img src="https://img.shields.io/badge/-agentcore--samples-FF9900?logo=amazonaws&logoColor=white" height="24"> **[agentcore-samples](https://github.com/awslabs/agentcore-samples)** `★ 3.6k` | [README referenced memory_observability.py that no longer exists in the repo](https://github.com/awslabs/agentcore-samples/pull/2458) | `docs` | ![approved](https://img.shields.io/badge/approved-0969da?style=flat-square) |
| <img src="https://img.shields.io/badge/-agentcore--samples-FF9900?logo=amazonaws&logoColor=white" height="24"> **[agentcore-samples](https://github.com/awslabs/agentcore-samples)** `★ 3.6k` | [WebSearch tool lookup silently exited 0 on failure; now exits nonzero so callers can detect the error](https://github.com/awslabs/agentcore-samples/pull/2457) | `bug` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |

<h4>LLM gateway & runtime · 9/37</h4>

| Project | Fix | Type/Description | Status |
| :-- | :-- | :--: | :--: |
| <img src="https://img.shields.io/badge/-LiteLLM-FF6F00?logo=lightning&logoColor=white" height="24"> **[litellm](https://github.com/BerriAI/litellm)** `★ 63k` | [Missing images in Nova Canvas triggered retryable 500s instead of 400s](https://github.com/BerriAI/litellm/pull/52542) | `error propagation` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-LiteLLM-FF6F00?logo=lightning&logoColor=white" height="24"> **[litellm](https://github.com/BerriAI/litellm)** `★ 63k` | [Unsupported providers crashed file endpoints with 500s](https://github.com/BerriAI/litellm/pull/52850) | `error propagation` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-LiteLLM-FF6F00?logo=lightning&logoColor=white" height="24"> **[litellm](https://github.com/BerriAI/litellm)** `★ 63k` | [Invalid duration suffixes silently corrupted budget resets](https://github.com/BerriAI/litellm/pull/52851) | `backward compat` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-LiteLLM-FF6F00?logo=lightning&logoColor=white" height="24"> **[litellm](https://github.com/BerriAI/litellm)** `★ 63k` | [Batch listing errors reported wrong HTTP method from copy-paste](https://github.com/BerriAI/litellm/pull/53337) | `error handler` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-LiteLLM-FF6F00?logo=lightning&logoColor=white" height="24"> **[litellm](https://github.com/BerriAI/litellm)** `★ 63k` | [Per-deployment health check messages unsupported via model_info](https://github.com/BerriAI/litellm/pull/55089) | `feature` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-IBM-052FAD?logo=ibm&logoColor=white" height="24"> **[mcp-context-forge](https://github.com/IBM/mcp-context-forge)** `★ 4.9k` | [success flag not recomputed after TOOL_POST_INVOKE plugin hook](https://github.com/IBM/mcp-context-forge/pull/7756) | `bug fix` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-IBM-052FAD?logo=ibm&logoColor=white" height="24"> **[mcp-context-forge](https://github.com/IBM/mcp-context-forge)** `★ 4.9k` | [ca_certificate passed as bytes instead of str crashed TLS refresh](https://github.com/IBM/mcp-context-forge/pull/7794) | `type handling` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-IBM-052FAD?logo=ibm&logoColor=white" height="24"> **[mcp-context-forge](https://github.com/IBM/mcp-context-forge)** `★ 4.9k` | [Non-object request body schemas broke REST tools called via MCP](https://github.com/IBM/mcp-context-forge/pull/7795) | `type handling` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-AWS-232F3E?logo=amazonaws&logoColor=white" height="24"> **[awslabs/mcp](https://github.com/awslabs/mcp)** `★ 10k` | [Enum-typed Lambda handler params had no JSON Schema type field](https://github.com/awslabs/mcp/pull/5222) | `bug fix` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |

<h4>AI observability & cost · 1/37</h4>

| Project | Fix | Type/Description | Status |
| :-- | :-- | :--: | :--: |
| <img src="https://img.shields.io/badge/-OpenLIT-4A90D9?logo=opentelemetry&logoColor=white" height="24"> **[openlit](https://github.com/openlit/openlit)** `★ 3.1k` | [Finish reasons leaked Python enum repr into telemetry](https://github.com/openlit/openlit/pull/1975) | `data integrity` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |

<h4>AI security & agents · 10/37</h4>

| Project | Fix | Type/Description | Status |
| :-- | :-- | :--: | :--: |
| <img src="https://img.shields.io/badge/-ServiceNow-62D84E?logo=servicenow&logoColor=white" height="24"> **[AgentLab](https://github.com/ServiceNow/AgentLab)** `★ 668` | [LLM calls had no carbon or energy tracking](https://github.com/ServiceNow/AgentLab/pull/343) | `observability` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-Oracle-F80000?logo=oracle&logoColor=white" height="24"> **[ou-generativeai-pro](https://github.com/oracle-university-labs/ou-generativeai-pro)** `★ 187` | [Runtime crashes across agentic AI lab modules](https://github.com/oracle-university-labs/ou-generativeai-pro/pull/14) | `crash fix` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-crewAI-FF5A1F?logo=data:image/svg+xml;base64,PHN2Zy8+&logoColor=white" height="24"> **[crewAI](https://github.com/crewAIInc/crewAI)** `★ 61k` | [CacheHandler parameter shadowed Python's input() builtin](https://github.com/crewAIInc/crewAI/pull/9642) | `code quality` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-crewAI-FF5A1F?logo=data:image/svg+xml;base64,PHN2Zy8+&logoColor=white" height="24"> **[crewAI](https://github.com/crewAIInc/crewAI)** `★ 61k` | [AnthropicThinkingConfig rejected 'adaptive' budget_tokens mode](https://github.com/crewAIInc/crewAI/pull/10222) | `type safety` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-OpenHands-6366F1?logo=data:image/svg+xml;base64,PHN2Zy8+&logoColor=white" height="24"> **[software-agent-sdk](https://github.com/OpenHands/software-agent-sdk)** `★ 1.4k` | [RemoteWorkspace rejected pathlib.Path for working_dir](https://github.com/OpenHands/software-agent-sdk/pull/7069) | `type handling` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-Microsoft-0078D4?logo=microsoft&logoColor=white" height="24"> **[AI-Red-Teaming-Playground-Labs](https://github.com/microsoft/AI-Red-Teaming-Playground-Labs)** `★ 2.3k` | [Notebooks used deprecated PyRIT v0.9 orchestrator API](https://github.com/microsoft/AI-Red-Teaming-Playground-Labs/pull/74) | `API migration` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-Microsoft-0078D4?logo=microsoft&logoColor=white" height="24"> **[presidio](https://github.com/data-privacy-stack/presidio)** `★ 12k` | [Indian driving licence numbers had no PII detection](https://github.com/data-privacy-stack/presidio/pull/2564) | `recognizer` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-Microsoft-0078D4?logo=microsoft&logoColor=white" height="24"> **[presidio](https://github.com/data-privacy-stack/presidio)** `★ 12k` | [SgFinRecognizer accepted structurally valid but checksum-invalid NRICs](https://github.com/data-privacy-stack/presidio/pull/2591) | `recognizer` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-AWS-232F3E?logo=amazonaws&logoColor=white" height="24"> **[agent-plugins](https://github.com/awslabs/agent-plugins)** `★ 953` | [Dollar-digit sequences in skill text triggered shell argument substitution](https://github.com/awslabs/agent-plugins/pull/313) | `bug fix` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |
| <img src="https://img.shields.io/badge/-NVIDIA-76B900?logo=nvidia&logoColor=white" height="24"> **[garak](https://github.com/NVIDIA/garak)** `★ 10k` | [Ollama HTTP 400/401/403 errors retried instead of failing fast; auth error message references active key location](https://github.com/NVIDIA/garak/pull/2622) | `error handling` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |

<h4>GPU Compute & Compiler · 1/37</h4>

| Project | Fix | Type/Description | Status |
| :-- | :-- | :--: | :--: |
| <img src="https://img.shields.io/badge/-ROCm-ED1C24?logo=amd&logoColor=white" height="24"> **[rocm-libraries](https://github.com/ROCm/rocm-libraries)** `★ 487` | [Direct exec-mask replacement left first span ungrouped, breaking DAG scheduler edges](https://github.com/ROCm/rocm-libraries/pull/17261) | `bug fix` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |

<h4>AI Document Processing · 1/37</h4>

| Project | Fix | Type/Description | Status |
| :-- | :-- | :--: | :--: |
| <img src="https://img.shields.io/badge/-docling--mcp-0057B7?logo=ibm&logoColor=white" height="24"> **[docling-mcp](https://github.com/docling-project/docling-mcp)** `★ 805` | [Cold-start model loading exceeded MCP timeout; --preload-models flag moves cost to server startup](https://github.com/docling-project/docling-mcp/pull/163) | `feature` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |

<h4>AWS ML Infrastructure · 1/37</h4>

| Project | Fix | Type/Description | Status |
| :-- | :-- | :--: | :--: |
| <img src="https://img.shields.io/badge/-Step%20Functions%20SDK-FF9900?logo=amazonaws&logoColor=white" height="24"> **[aws-step-functions-data-science-sdk-python](https://github.com/aws/aws-step-functions-data-science-sdk-python)** `★ 301` | [Package import silenced all third-party loggers by mutating root logger level](https://github.com/aws/aws-step-functions-data-science-sdk-python/pull/205) | `bug` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |

<h4>AI Security · 1/37</h4>

| Project | Fix | Type/Description | Status |
| :-- | :-- | :--: | :--: |
| <img src="https://img.shields.io/badge/-modelscan-DC143C?logo=shield&logoColor=white" height="24"> **[modelscan](https://github.com/protectai/modelscan)** `★ 801` | [Skip category name was absent from __str__; now shows [SCAN_NOT_SUPPORTED] etc. so users see why a file was skipped](https://github.com/protectai/modelscan/pull/400) | `bug` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |

<h4>AI Agents & Memory · 1/37</h4>

| Project | Fix | Type/Description | Status |
| :-- | :-- | :--: | :--: |
| <img src="https://img.shields.io/badge/-semantic--kernel-00BCF2?logo=microsoft&logoColor=white" height="24"> **[semantic-kernel](https://github.com/microsoft/semantic-kernel)** `★ 28.8k` | [QdrantCollection == None / != None filter crashed with Pydantic ValidationError; now uses FieldCondition(is_null=) for null payload checks](https://github.com/microsoft/semantic-kernel/pull/15007) | `bug` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |

<h4>AI Agents & Security · 1/37</h4>

| Project | Fix | Type/Description | Status |
| :-- | :-- | :--: | :--: |
| <img src="https://img.shields.io/badge/-semantic--kernel-00BCF2?logo=microsoft&logoColor=white" height="24"> **[semantic-kernel](https://github.com/microsoft/semantic-kernel)** `★ 28.8k` | [pybars4 (CVE-2026-119716) made optional via new handlebars extra; HandlebarsPromptTemplate raises ImportError with install hint when absent](https://github.com/microsoft/semantic-kernel/pull/15008) | `security` | ![in review](https://img.shields.io/badge/in_review-e3b341?style=flat-square) |

<!-- AUTO:OSS:END -->

---

## Projects

### AI Agent Evidence-to-Action Reliability

A research framework investigating whether agents that interpret evidence correctly also select and execute appropriate actions. Quantifies the gap between "understanding" and "doing" that most evaluations miss.

[View project](https://github.com/todkarsant/AI-Agent-Evidence-to-Action-Reliability)

### LLM Evaluation and Observability Platform

A reproducible evaluation platform that detects regressions across model versions, prompt variants, and retrieval strategies — catching quality drift before it reaches users.

[View project](https://github.com/todkarsant/LLM-Evaluation-Observability-Platform)

### Trade Finance Document Intelligence

Designed a multi-stage document extraction workflow for Letters of Credit, combining PDF processing, section-aware chunking, retrieval and structured field extraction with validation. Human reviewers now verify AI output instead of doing the work themselves.

[View project](https://github.com/todkarsant/Trade-Finance-Document-Intelligence)

### SWARM — Smart Workflow Agents for Reporting & Metrics

A multi-agent conversational system — 7 specialist agents orchestrated by LangGraph — that translates plain English questions into live analytics with charts and tables. Users ask "Show me EBITDA trend for Q3" and get answers in seconds, not days.

[View project](https://github.com/todkarsant/Multi-agent-orchestration)

---

## Toolkit

<div align="center">

<img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangGraph" />
<img src="https://img.shields.io/badge/Azure_OpenAI-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white" alt="Azure OpenAI" />
<img src="https://img.shields.io/badge/MCP-000000?style=for-the-badge&logo=modelcontextprotocol&logoColor=white" alt="Model Context Protocol" />
<img src="https://img.shields.io/badge/RAG_%2F_Vector_DBs-0EA5E9?style=for-the-badge&logo=databricks&logoColor=white" alt="RAG and Vector Databases" />

<img src="https://skillicons.dev/icons?i=python,fastapi,docker,postgres,redis,azure,git&perline=10" alt="Python, FastAPI, Docker, PostgreSQL, Redis, Azure, Git" />

</div>

---

## Credentials

- **400+ research citations** — [Google Scholar](https://scholar.google.com/citations?hl=en&user=YLQtVPYAAAAJ)
- **Ph.D.** — applied research background in sustainable materials
- **2 enterprise AI systems in production** — document intelligence + conversational analytics

