
from app.services.embeddings import embedding_service
from app.integrations.qdrant_client import qdrant_service
from app.integrations.groq_client import groq_service
from app.integrations.redis_client import redis_service


class RAGService:
    """Handle custom Retrieval-Augmented Generation."""

    def retrieve_context(
        self,
        question: str,
        limit: int = 5,
    ) -> str:
        """Retrieve relevant document chunks."""

        query_embedding = embedding_service.generate_embedding(
            question
        )

        results = qdrant_service.search_chunks(
            query_embedding=query_embedding,
            limit=limit,
        )

        context_parts = []

        for result in results:
            if result.payload and result.payload.get("text"):
                context_parts.append(result.payload["text"])

        return "\n\n".join(context_parts)

    def generate_answer(
        self,
        question: str,
        context: str,
        history: list[str],
    ) -> str:
        """Generate an answer using context and chat history."""

        conversation_history = "\n".join(history)

        prompt = f"""
You are a helpful AI assistant that answers questions
using uploaded documents.

Use the retrieved context to answer the question.
Use conversation history to understand follow-up questions.
If the answer is not available in the context,
clearly say that you do not have enough information.

Conversation History:
{conversation_history}

Retrieved Context:
{context}

Current Question:
{question}

Answer:
"""

        return groq_service.generate_response(prompt)

    def ask(
        self,
        question: str,
        session_id: str,
    ) -> dict[str, str]:
        """Execute a conversational RAG pipeline."""

        history = redis_service.get_history(session_id)

        context = self.retrieve_context(question)

        answer = self.generate_answer(
            question=question,
            context=context,
            history=history,
        )

        redis_service.save_message(
            session_id,
            "user",
            question,
        )

        redis_service.save_message(
            session_id,
            "assistant",
            answer,
        )

        return {
            "question": question,
            "answer": answer,
            "session_id": session_id,
        }


rag_service = RAGService()
