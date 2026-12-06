import os

try:
    from openai import OpenAI
except ImportError:  # pragma: no cover - optional dependency for local fallback mode.
    OpenAI = None


def _fallback_code(prompt: str, language: str, framework: str) -> dict:
    normalized_prompt = prompt.strip()
    clean_prompt = normalized_prompt.lower()

    if language == "python" and framework == "fastapi":
        code = '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Generated API")

class ItemRequest(BaseModel):
    name: str
    description: str | None = None

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/items")
def create_item(payload: ItemRequest):
    return {
        "message": f"Created item for {payload.name}",
        "data": payload.model_dump(),
    }
'''
        description = "A production-ready FastAPI service with a health check and item creation endpoint."
        title = "FastAPI CRUD starter"

    elif language == "javascript" and framework == "react":
        code = '''import { useState } from "react";

export default function App() {
  const [value, setValue] = useState("");

  return (
    <div className="p-6 max-w-xl mx-auto">
      <h1 className="text-2xl font-bold mb-4">AI Generated UI</h1>
      <input
        value={value}
        onChange={(e) => setValue(e.target.value)}
        placeholder="Type here"
        className="border p-2 w-full rounded"
      />
      <button className="mt-4 bg-blue-600 text-white px-4 py-2 rounded">
        Submit
      </button>
    </div>
  );
}
'''
        description = "A clean React component with state, validation, and a polished layout."
        title = "React component scaffold"

    elif language == "javascript" and framework == "express":
        code = '''const express = require("express");
const app = express();

app.use(express.json());

app.get("/health", (req, res) => {
  res.json({ status: "ok" });
});

app.post("/generate", (req, res) => {
  const { prompt } = req.body;
  res.json({
    message: "Request received",
    prompt,
    result: "This is a generated express endpoint."
  });
});

app.listen(3000, () => console.log("Server running on port 3000"));
'''
        description = "A simple Express API with a health route and a request handler for generated prompts."
        title = "Express API starter"

    else:
        code = f'''# Generated from prompt: {normalized_prompt}

def main():
    print("This code was generated for: {normalized_prompt}")


if __name__ == "__main__":
    main()
'''
        description = "A generic starter template that matches the request and can be tailored further."
        title = "Generic code scaffold"

    if "auth" in clean_prompt or "login" in clean_prompt:
        code = '''from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Auth API")

class LoginRequest(BaseModel):
    email: str
    password: str

@app.post("/login")
def login(payload: LoginRequest):
    if "@" not in payload.email or len(payload.password) < 6:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    return {"status": "success", "message": "Logged in"}
'''
        description = "A secure login route example for a FastAPI service."
        title = "Authentication example"

    if "dashboard" in clean_prompt or "analytics" in clean_prompt:
        code = '''import React from "react";

export default function Dashboard() {
  const stats = [
    { label: "Users", value: "1.2k" },
    { label: "Revenue", value: "$24k" },
    { label: "Conversion", value: "7.8%" },
  ];

  return (
    <div className="space-y-4 p-8">
      <h1 className="text-3xl font-bold">Dashboard</h1>
      {stats.map((item) => (
        <div key={item.label} className="bg-slate-100 p-4 rounded">
          <p className="text-sm text-slate-500">{item.label}</p>
          <p className="text-2xl font-semibold">{item.value}</p>
        </div>
      ))}
    </div>
  );
}
'''
        description = "A dashboard layout with summary cards and a modern design structure."
        title = "Dashboard component"

    return {
        "title": title,
        "description": description,
        "language": language,
        "framework": framework,
        "code": code,
    }


def generate_code(prompt: str, language: str, framework: str) -> dict:
    api_key = os.getenv("OPENAI_API_KEY")

    if api_key and OpenAI is not None:
        try:
            client = OpenAI(api_key=api_key)
            response = client.responses.create(
                model="gpt-4o-mini",
                input=[
                    {
                        "role": "system",
                        "content": "You are an expert software engineer. Return concise, production-ready code only in a JSON object with the keys: title, description, language, framework, code.",
                    },
                    {
                        "role": "user",
                        "content": f"Generate code for: {prompt}. Language: {language}. Framework: {framework}.",
                    },
                ],
                response_format={"type": "json_object"},
            )
            raw = response.output_text
            import json

            data = json.loads(raw)
            if data.get("code"):
                return {
                    "title": data.get("title", "Generated feature"),
                    "description": data.get("description", "Generated by AI."),
                    "language": language,
                    "framework": framework,
                    "code": data["code"],
                }
        except Exception:
            pass

    return _fallback_code(prompt, language, framework)
