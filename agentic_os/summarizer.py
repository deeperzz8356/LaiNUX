from .state import AgentState
from .utils.logger import logger
import json

class SummarizerNode:
    """
    Turns the raw execution results into:
    - 'answer': a direct, chat-style reply to the user's question (shown in the chat).
    - 'summary': a human-readable report of what the system did (shown in the details panel).
    """
    def __init__(self, model, max_output_chars=6000):
        self.model = model
        self.max_output_chars = max_output_chars

    def _results_text(self, state: AgentState):
        """Pair each plan step with its tool output, truncated so the prompt stays small."""
        lines = []
        for i, output in enumerate(state.get("tool_outputs") or []):
            step = state["plan"][i] if i < len(state.get("plan") or []) else "(step)"
            text = output if isinstance(output, str) else json.dumps(output, indent=2, default=str)
            lines.append(f"Step {i + 1}: {step}\nResult: {text}")
        results = "\n\n".join(lines) or "(no results)"
        if len(results) > self.max_output_chars:
            results = results[:self.max_output_chars] + "\n... [truncated]"
        return results

    def _build_answer(self, state: AgentState, results: str):
        prompt = f"""
        You are LaiNUX, a friendly assistant built into the user's operating system.

        The user asked: "{state["goal"]}"

        To answer, you already ran these actions and got these results:
        {results}

        Write your reply to the user, like a chat assistant would.
        RULES:
        1. Answer the question directly in the first sentence (real numbers, names, facts from the results).
        2. Do NOT talk about steps, tools, plans, "the system", or how you got the answer.
        3. If listing items, use a short markdown bullet list.
        4. If the results do not contain the answer, say so briefly and suggest what the user could try.
        5. Keep it short: usually 1-5 sentences.
        """
        return self.model.invoke(prompt).content.strip()

    def __call__(self, state: AgentState):
        logger.info("Summarizer: Translating results to simple human language...")
        results = self._results_text(state)

        try:
            state["answer"] = self._build_answer(state, results)
        except Exception as e:
            logger.error(f"Summarizer failed to build answer: {e}")
            state["answer"] = state.get("final_result") or "Sorry, I could not produce an answer for that request."

        # Prepare context for the human-readable report
        context = {
            "initial_goal": state["goal"],
            "steps_taken": state["plan"],
            "final_ai_output": state["final_result"],
            "status": state["status"]
        }

        prompt = f"""
        Given the following execution data from the Agentic AI Operating System,
        provide a simple and concise explanation in FRIENDLY HUMAN LANGUAGE.

        Mention:
        1. What the user originally wanted.
        2. What the system actually did (the core actions).
        3. The final decision/result and if it was successful.
        4. Any major obstacles encountered (like missing tools or errors).

        CONTEXT:
        {json.dumps(context, indent=2, default=str)}

        STEP RESULTS:
        {results}

        Keep it to 2-3 short paragraphs. No jargon.
        """

        try:
            summary_res = self.model.invoke(prompt).content.strip()
            state["summary"] = summary_res
            logger.info("Summarizer complete.")
        except Exception as e:
            logger.error(f"Summarizer failed: {e}")
            state["summary"] = "The system encountered an error while summarizing the result, but the core task is complete."

        return state
