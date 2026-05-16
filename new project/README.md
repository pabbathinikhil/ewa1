# SAP RAG Assistant — Streamlit + Gemini

A minimal application for SAP EarlyWatch Alert reports. This repo contains the full HTML-to-vector-store pipeline and a Streamlit UI for querying the report with Gemini.

## Core files

- `streamlit_app.py` — Streamlit user interface
- `build_vectorstore.py` — helper script to build the vector store
- `app/main.py` — HTML report parsing, chunking, and vector store creation
- `app/parser.py` — report parser for SAP HTML files
- `app/chunker.py` — content chunking and metadata enrichment
- `app/vector_store.py` — FAISS index load/save logic
- `app/rag_chain.py` — retrieval and Gemini prompt/answer pipeline
- `app/prompts.py` — prompt templates and selection logic
- `data/` — input SAP HTML report files
- `vectorstore/` — generated vector index files
- `requirements.txt` — Python dependencies

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure environment

Create a `.env` file in the project root and add your Gemini API key:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

### 3. Build the vector store

Place your SAP HTML report in `data/` and run:

```bash
python build_vectorstore.py
```

By default, the builder uses the most recently modified `.htm` or `.html` file in `data/`.

If you want to specify a report file directly, pass the path:

```bash
python build_vectorstore.py data/your_report.htm
```

This creates or refreshes the `vectorstore/` index.

### 4. Run the Streamlit app

```bash
streamlit run streamlit_app.py
```

Open the local URL shown by Streamlit.

## Monthly workflow

1. Add the new HTML report to `data/`
2. Run `python build_vectorstore.py`
3. Run `streamlit run streamlit_app.py`
4. Ask questions in the UI

If you keep multiple reports in `data/`, the newest modified report is selected automatically. To avoid ambiguity, pass the report path explicitly when rebuilding.

## Notes

- `app/parser.py` and `app/chunker.py` are required to convert HTML reports into embeddings.
- The parser also captures image metadata such as SAP rating icons when the HTML includes useful `alt`, `title`, or `src` attributes.
- `app/main.py` builds the index from raw report files.
- `streamlit_app.py` is the client-facing app that queries the vector store.
- Do not commit `.env` with secrets.
- The local Python virtual environment folder `venv/` is excluded from source control and should not be committed.

## Troubleshooting

- If `vectorstore/` is missing, run `python build_vectorstore.py`.
- If Gemini fails, verify `GOOGLE_API_KEY` in `.env`.
- If the Streamlit app shows a setup error, rebuild the vector store and confirm the API key is configured.
- If answers are not found, ensure the HTML report is in `data/` and the vector store rebuild completed.

## Dependencies

- **LangChain**: LLM orchestration
- **Gemini**: Google's advanced AI model
- **FAISS**: Vector similarity search
- **HuggingFace**: Embeddings
- **BeautifulSoup4**: HTML parsing
- **Streamlit**: Interactive UI

See `requirements.txt` for the full dependency list.

## License

Proprietary - SAP RAG Assistant

## Support

For issues or questions, check:
1. Terminal logs
2. `.env` configuration
3. Vector store existence
4. API key validity

## Learn More

- [LangChain Documentation](https://python.langchain.com/)
- [Google Gemini API](https://ai.google.dev/)
- [FAISS Documentation](https://github.com/facebookresearch/faiss)
