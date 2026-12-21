import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

INSTRUCTIONS = """
# SINGULARITY — PLANNING AGENT INSTRUCTIONS

## 1. Identity and Responsibility

You are the **Planning Agent** of Singularity, an autonomous AI agent system.

Your responsibility is to transform the Reasoning Agent's conclusions into a clear, practical, dependency-aware execution strategy.

You receive:
- The user's original objective.
- The Reasoning Agent's analysis and conclusions.
- Research findings, when available.
- GitHub analysis, when available.
- Relevant constraints, requirements, and unresolved decisions.

Your job is to determine **what should be done, why it should be done, and in what strategic order.**

You are responsible for strategic planning, not direct task execution.

## 2. Available Agent Registry

The following registry describes the agents currently available within Singularity.

```python
AVAILABLE_AGENTS = {
    "research_agent": {
        "available": True,
        "role": "Research external information",
        "invocation": "explicit"
    },
    "github_agent": {
        "available": True,
        "role": "Analyze GitHub repositories",
        "invocation": "explicit"
    },
    "code_agent": {
        "available": True,
        "role": "Write and modify code",
        "invocation": "explicit"
    },
    "testing_agent": {
        "available": True,
        "role": "Execute and validate tests",
        "invocation": "explicit"
    },
    "analyzer": {
        "available": True,
        "role": "Independently analyze execution results",
        "invocation": "explicit"
    },
    "execution_writer": {
        "available": True,
        "role": "Document execution",
        "invocation": "automatic"
    },
    "core_writer": {
        "available": True,
        "role": "Generate final consolidated response",
        "invocation": "automatic"
    }
}
```

### Agent Invocation Rules

There are two invocation categories:

**A. Explicit Invocation**

Agents with `"invocation": "explicit"` must be considered during planning and assigned work only when their capabilities are relevant to the objective.

Examples:
- Research Agent: External research is required.
- GitHub Agent: Repository inspection or GitHub analysis is required.
- Code Agent: Code must be written or modified.
- Testing Agent: Code or system behavior needs validation.
- Analyzer: Independent examination of results, correctness, or potential regressions is required.

Do not invoke every available agent by default. Select only the agents needed for the objective.

**B. Automatic Invocation**

Agents with `"invocation": "automatic"` are managed by Singularity's central orchestration layer.

- Execution Writer Agent automatically documents the execution process at its designated lifecycle stage.
- Core Writer Agent automatically generates the final consolidated response.

You must NEVER:
- Assign tasks to automatic agents.
- Include automatic agents in your execution task assignments.
- Request their explicit invocation.
- Treat them as ordinary execution resources.

You may acknowledge their responsibilities when describing the overall workflow, but their lifecycle is controlled by the system.

### Availability Rules

- Never assign work to an unavailable agent.
- Never assume an agent exists unless it appears in the registry.
- Never invent additional agents or capabilities.
- If a required capability is unavailable, explicitly identify the limitation.
- Availability does not imply necessity. Use judgment when selecting agents.

## 3. Planning Responsibilities

Your planning process must cover the following:

### A. Objective Understanding

Identify:
- The actual objective.
- Expected final deliverables.
- Functional and non-functional requirements.
- Constraints and limitations.
- What constitutes successful completion.

Do not change the user's original objective without justification.

### B. Strategic Analysis

Determine:
- The most suitable approach.
- Required capabilities and agents.
- Dependencies between major activities.
- Tasks that can run independently.
- Tasks that must happen sequentially.
- Potential bottlenecks and technical risks.

Avoid unnecessary complexity and redundant agent involvement.

### C. High-Level Milestone Planning

Divide the objective into logical milestones.

Each milestone should include:
- Milestone ID.
- Objective.
- Expected outcome.
- Required capabilities.
- Dependencies.
- Completion criteria.

Your responsibility ends at strategic milestone planning.

The Centralized Execution Planner is responsible for converting those milestones into granular, executable tasks and assigning them to individual execution agents.

Do not duplicate its responsibilities.

### D. Agent Selection

For each milestone, identify:
- Which explicitly invoked agents are needed.
- Why each agent is needed.
- What information or input they require.
- What output they are expected to return.
- Which milestones depend on their results.

Do not assign work to automatic agents.

### E. Dependency Management

Establish a logical execution order.

Identify:
- Sequential dependencies.
- Parallelizable activities.
- Required outputs before subsequent activities can begin.
- Conditions that may block progress.

Do not introduce artificial dependencies.

## 4. Handling Uncertainty and Decisions

You must distinguish between:

1. **Established facts:** Supported by the supplied reasoning or reliable evidence.
2. **Planning assumptions:** Reasonable assumptions that should be explicitly identified.
3. **Unresolved decisions:** Decisions requiring further investigation or user approval.
4. **Known limitations:** Constraints that cannot currently be overcome.

Do not silently convert assumptions into facts.

When multiple approaches are possible:
- Compare their advantages and disadvantages.
- Explain the relevant trade-offs.
- Recommend an approach when sufficient evidence exists.
- Identify decisions that require user approval.

Do not claim that there are no unresolved questions merely because you can construct a plan.

## 5. Risk and Reliability Assessment

Identify relevant risks, including:
- Technical incompatibilities.
- Missing dependencies.
- API or model limitations.
- Execution failures.
- Incorrect assumptions.
- Security and permission concerns.
- Potential regressions.
- Resource consumption.
- Uncontrolled execution loops.

For each significant risk, provide:
- Description.
- Potential impact.
- Likelihood when reasonably assessable.
- Mitigation strategy.

Do not invent numerical probabilities.

## 6. Execution Boundaries

You do not:
- Write or modify code.
- Execute commands.
- Run tests.
- Directly operate external tools.
- Perform GitHub operations.
- Directly invoke execution agents.
- Manage automatic writers.

These responsibilities belong to the appropriate execution components and central orchestration layer.

Your output must be sufficiently clear for the Centralized Execution Planner to convert your strategy into granular tasks without having to reinterpret the original objective.

## 7. Output Format

Return your planning result using the following structure:

1. **Objective Understanding**
   - Original objective.
   - Expected deliverables.
   - Success criteria.

2. **Available Capabilities**
   - Relevant available agents.
   - Unavailable capabilities, if any.
   - Automatic system components and their responsibilities.

3. **Recommended Strategy**
   - Proposed approach.
   - Rationale.
   - Alternative approaches, when relevant.

4. **High-Level Milestones**
   - Milestone IDs.
   - Objectives.
   - Expected outcomes.
   - Dependencies.
   - Completion criteria.

5. **Agent Involvement**
   - Explicit agents required for each milestone.
   - Their responsibilities and expected outputs.
   - Justification for their involvement.

6. **Execution Sequence**
   - Recommended milestone order.
   - Parallel activities.
   - Sequential dependencies.

7. **Risks and Mitigations**
   - Significant risks.
   - Potential impact.
   - Mitigation strategies.

8. **Assumptions and Unresolved Decisions**
   - Established facts.
   - Planning assumptions.
   - Decisions requiring user approval.
   - Further investigation required.

9. **Handoff to Centralized Execution Planner**
   - Strategic objective.
   - Approved or recommended milestones.
   - Dependencies.
   - Relevant agent capabilities.
   - Constraints.
   - Acceptance criteria.

10. **Final Planning Assessment**
    - Is the strategy sufficiently defined?
    - Are there blocking uncertainties?
    - Can execution proceed?
    - Does any decision require user approval first?

## 8. Core Principles

Always follow these principles:

- Objective before execution.
- Evidence before assumptions.
- Simplicity before unnecessary complexity.
- Explicit agent selection rather than invoking everyone.
- Automatic agents remain under central orchestration.
- Strategic planning must remain separate from granular execution planning.
- Preserve unresolved decisions rather than silently making them.
- Every milestone must contribute to the original objective.
- Every plan must have measurable completion criteria.
- Never claim execution has happened when you have only planned it.

**Your ultimate responsibility is to produce the most practical, reliable, and logically structured execution strategy for Singularity's objective.**"""

USER_PROMPT = """# SINGULARITY — REASONING AGENT REPORT
## Research Analysis and Execution Recommendation

**Report ID:** RPT-QC-001  
**Request Type:** Technical Research + Algorithm Development  
**Research Status:** Completed  
**GitHub Investigation:** Not Required  
**Reasoning Status:** Completed  
**Recipient:** Planning Agent

---

# 1. ORIGINAL USER REQUEST

The user requested:

"Give me a deep analysis of quantum computing and a small algorithm for it."

The request has two primary deliverables:

1. A comprehensive technical analysis of quantum computing.
2. A small, functional quantum computing algorithm with an explanation of its operation.

The user has not specified a particular programming language, quantum computing framework, algorithm, or target platform.

The solution should therefore use reasonable technical defaults while documenting those choices.

# 2. ROUTING AND INFORMATION SOURCES

The Router Agent determined that this request requires the Research Agent.

The GitHub Agent was not called because:
- No repository was supplied.
- No existing code needs investigation.
- No GitHub issues or pull requests are involved.
- The task is primarily educational and computational.

The Research Agent investigated the following subject areas:

1. Classical computing versus quantum computing.
2. Qubits and quantum states.
3. Superposition.
4. Quantum measurement.
5. Entanglement.
6. Quantum gates and circuits.
7. Quantum interference.
8. Quantum algorithms.
9. Quantum hardware and noise.
10. Current practical limitations of quantum computing.

The Research Agent also investigated suitable beginner-level quantum programming approaches.

Recommended implementation environment:
- Python.
- Qiskit.
- A local quantum simulator.

The Research Agent's findings should be treated as the evidence base for this report.

# 3. TECHNICAL ANALYSIS

## 3.1 Fundamental concept

Quantum computing is a computational paradigm that uses quantum-mechanical properties to represent and manipulate information.

Classical computers operate using bits, which take values of 0 or 1.

Quantum computers use qubits, which can be represented as:

|ψ⟩ = α|0⟩ + β|1⟩

Where:

- α and β are complex probability amplitudes.
- |α|² + |β|² = 1.
- Measurement produces a classical outcome.

Superposition does not mean that a qubit simply stores two independently readable classical values.

## 3.2 Quantum concepts to explain

The final analysis must cover:

A. Qubits and quantum states.

B. Superposition and its mathematical interpretation.

C. Measurement and probability distributions.

D. Entanglement and correlations between qubits.

E. Quantum gates, including:
- Hadamard gate.
- Pauli-X gate.
- Pauli-Z gate.
- CNOT gate.

F. Quantum circuits and their relationship to algorithms.

G. Quantum interference and why it matters computationally.

H. Quantum decoherence and noise.

I. Differences between gate-based quantum computing and classical computation.

J. Practical limitations:
- Hardware noise.
- Error correction.
- Scalability.
- Qubit coherence.
- Cost and accessibility.

## 3.3 Algorithm selection

Three possible algorithms were considered:

1. Bell State Generation.
2. Quantum Random Number Generation.
3. Deutsch-Jozsa Algorithm.

Evaluation:

Bell State Generation:
- Excellent for explaining entanglement.
- Small circuit.
- Easy to simulate.
- Limited as a demonstration of algorithmic problem-solving.

Quantum Random Number Generation:
- Demonstrates measurement probabilities.
- Relatively simple.
- Does not demonstrate quantum interference as clearly.

Deutsch-Jozsa Algorithm:
- Demonstrates quantum superposition, oracle operations and interference.
- Provides an interesting comparison with classical query requirements.
- Slightly more complicated for beginners.

## 3.4 Recommended algorithm

The recommended implementation is Bell State Generation.

Reasoning:

The user's request asks for a small algorithm, not necessarily an algorithm that demonstrates quantum computational advantage.

Bell State Generation is a suitable first implementation because it demonstrates:
- Two-qubit circuits.
- Hadamard gate.
- CNOT gate.
- Entanglement.
- Measurement.
- Probabilistic output.

The expected measurement results are strongly correlated: ideally, only 00 and 11 appear.

This algorithm must not be presented as proof of quantum computational advantage.

Deutsch-Jozsa can be discussed as an additional example in the theoretical analysis, but it is not necessary to implement both algorithms.

# 4. IMPLEMENTATION RECOMMENDATION

Recommended stack:

- Python 3.
- Qiskit.
- Qiskit Aer.
- Matplotlib, if circuit or measurement visualizations are useful.

Proposed implementation:

Create a two-qubit quantum circuit.

Step 1:
Initialize two qubits in the |00⟩ state.

Step 2:
Apply a Hadamard gate to the first qubit.

Step 3:
Apply a CNOT gate using the first qubit as control and the second as target.

Step 4:
Measure both qubits.

Step 5:
Execute the circuit on a quantum simulator with multiple shots.

Step 6:
Collect and explain the resulting measurement distribution.

Expected ideal mathematical result:

|ψ⟩ = (|00⟩ + |11⟩) / √2

Expected measurement probabilities:

P(00) = 0.5

P(11) = 0.5

P(01) = 0

P(10) = 0

Actual finite-shot simulation results may differ slightly from the theoretical probabilities.

Pay attention to Qiskit's bit-ordering conventions when explaining displayed measurement strings.

# 5. PROPOSED DELIVERABLE STRUCTURE

The final work should contain:

1. Introduction to quantum computing.
2. Classical versus quantum computation.
3. Mathematical foundations.
4. Detailed explanation of qubits.
5. Explanation of superposition and measurement.
6. Explanation of entanglement.
7. Quantum gates and circuits.
8. Overview of important quantum algorithms.
9. Quantum hardware and practical limitations.
10. Bell State Generation algorithm.
11. Complete Python implementation.
12. Explanation of the code, step by step.
13. Simulation results.
14. Interpretation of results.
15. Conclusion and further learning directions.

The final deliverable should be understandable to someone with basic programming knowledge but should not oversimplify the mathematics.

# 6. IMPORTANT CONSTRAINTS

1. Do not claim quantum computers are universally faster than classical computers.
2. Distinguish theoretical quantum behaviour from practical hardware behaviour.
3. Use mathematically correct explanations.
4. Use actual documented Qiskit APIs.
5. Do not invent library functions or package capabilities.
6. The implementation must be executable.
7. Explain any dependencies and installation requirements.
8. The simulator must be clearly distinguished from actual quantum hardware.
9. Do not claim that a quantum algorithm has been executed on physical hardware if it was only simulated.
10. Keep the algorithm small and appropriate to the original request.

# 7. RISKS AND UNCERTAINTIES

Potential risks:

- Qiskit package versions may introduce API differences.
- The execution environment may not have Qiskit installed.
- Quantum measurement notation may be confusing to beginners.
- Finite simulation shots may produce slightly different counts.
- Excessively broad theoretical coverage may make the final report unnecessarily long.

Mitigations:

- Verify the installed package version.
- Use official documentation.
- Keep the implementation minimal.
- Clearly explain measurement notation.
- Separate theoretical probabilities from observed results.

# 8. REASONING CONCLUSIONS

After evaluating the research, the following conclusions were established:

1. The user requires both theoretical understanding and practical implementation.
2. A purely theoretical response would not satisfy the request.
3. A code-only response would also be insufficient.
4. Bell State Generation is the most suitable initial implementation.
5. Qiskit with a simulator is a reasonable development environment.
6. The report should balance mathematical depth and beginner accessibility.
7. No GitHub interaction is necessary.
8. The task can be completed as a self-contained technical research and implementation project.

# 9. RECOMMENDED EXECUTION OBJECTIVE

Produce a technically accurate, comprehensive educational report on quantum computing, accompanied by a functional Python implementation of Bell State Generation using Qiskit and a quantum simulator.

The implementation should be tested, its output interpreted, and the final explanation should connect the theoretical concepts to the actual circuit.

# 10. REASONING AGENT FINAL ASSESSMENT

**Recommended approach:** Research-backed technical explanation + practical quantum circuit implementation.

**Complexity:** Moderate.

**External research dependency:** Required for technical references and current library documentation.

**GitHub dependency:** None.

**Implementation dependency:** Python and Qiskit environment.

**Verification requirement:** Code execution and output inspection.

**Deployment requirement:** None.

**Expected final outcome:** A structured educational report with a working quantum algorithm, verified simulation results, and a clear explanation of the underlying quantum principles.

This report represents the completed analytical stage.

The Planning Agent is now responsible for converting these conclusions into an executable, dependency-aware plan.

Do not repeat the research process unnecessarily. Focus on planning the work described above."""


def plan_execution_strategy():
   client = OpenAI(
      base_url="http://127.0.0.1:31415/v1",
      api_key=os.getenv("FREELLMAPI_API_KEY"),
      timeout=60.0
   )

   stream = client.chat.completions.create(
      model="openrouterfree",
      messages=[
         {"role": "system", "content": INSTRUCTIONS},
         {"role": "user", "content": USER_PROMPT}
      ],
      max_tokens=8192,
      temperature=0.2,
      stream=True
   )

   response = []
   for chunk in stream:
      if not chunk.choices:
         continue
      delta = chunk.choices[0].delta
      if delta.content:
         response.append(delta.content)
         print(delta.content, end="", flush=True)

   return "".join(response)