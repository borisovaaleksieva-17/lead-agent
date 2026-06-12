from google.adk.tools.retrieval.vertex_ai_rag_retrieval import VertexAiRagRetrieval
from vertexai.preview import rag
from .. import config # To get the RAG_CORPUS ID

knowledge_base_tool = VertexAiRagRetrieval(
    name='knowledge_base_search',
    description=(
        'Use this tool for advanced, context-aware searches of a configured Vertex AI RAG corpus. It is best for finding specific documentation, case studies, and technical details when RAG_CORPUS is set.'
    ),
    rag_resources=[
        rag.RagResource(
            # This gets the RAG Corpus ID from your config file
            rag_corpus=config.RAG_CORPUS
        )
    ],
    # These settings are from the example and can be fine-tuned later
    similarity_top_k=10,
    vector_distance_threshold=0.6,
)