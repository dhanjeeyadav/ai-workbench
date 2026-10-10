Run app:
1. Go to m1w2_llm
2. Run command to run api
uvicorn api.main:app --reload

3. Go to browser
http://127.0.0.1:8000/docs

4. Click Try Out
Input Json:
curl -X 'POST' \
  'http://127.0.0.1:8000/task' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "task": "summarize"
}'

Response:
{
  "task": "summarize",
  "prompt_name": "summarize_v1.txt",
  "prompt": "Summarize the following text in 3 concise sentences.\n\nText:\n{text}"
}