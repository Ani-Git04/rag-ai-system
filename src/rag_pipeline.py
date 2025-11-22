"""
RAG pipeline for question answering and summarization
"""
from typing import List, Dict, Optional
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
from config import AVAILABLE_MODELS, MAX_NEW_TOKENS, TEMPERATURE, TOP_P, HF_TOKEN


class RAGPipeline:
    """RAG pipeline for generating answers and summaries"""
    
    def __init__(self, model_name: Optional[str] = None):
        self.model_name = model_name or list(AVAILABLE_MODELS.values())[0]
        self.tokenizer = None
        self.model = None
        self.generator = None
        self._load_model()
    
    def _load_model(self):
        """Load the Hugging Face model"""
        import torch
        
        # Check if CUDA is available
        device = 0 if torch.cuda.is_available() else -1
        
        try:
            # Use pipeline for easier text generation
            model_kwargs = {"trust_remote_code": True}
            if HF_TOKEN:
                model_kwargs["token"] = HF_TOKEN
            
            self.generator = pipeline(
                "text-generation",
                model=self.model_name,
                tokenizer=self.model_name,
                device=device,
                model_kwargs=model_kwargs
            )
        except Exception as e:
            print(f"Error loading model {self.model_name}: {str(e)}")
            # Fallback to a smaller model
            try:
                fallback_model = "gpt2"
                self.generator = pipeline(
                    "text-generation",
                    model=fallback_model,
                    device=device
                )
                self.model_name = fallback_model
                print(f"Using fallback model: {fallback_model}")
            except Exception as e2:
                raise ValueError(f"Failed to load any model: {str(e2)}")
    
    def change_model(self, model_key: str):
        """Change the model being used"""
        if model_key in AVAILABLE_MODELS:
            self.model_name = AVAILABLE_MODELS[model_key]
            self._load_model()
        else:
            raise ValueError(f"Model {model_key} not found in available models")
    
    def generate_summary(self, context: str, max_length: int = 200) -> str:
        """
        Generate a bullet-point summary of the content
        
        Args:
            context: Content to summarize
            max_length: Maximum length of summary
            
        Returns:
            Summary text in bullet points
        """
        prompt = f"""Summarize the following content in short bullet points:

{context[:3000]}

Summary in bullet points:
"""
        
        try:
            result = self.generator(
                prompt,
                max_new_tokens=min(max_length, MAX_NEW_TOKENS),
                temperature=TEMPERATURE,
                top_p=TOP_P,
                do_sample=True,
                num_return_sequences=1
            )
            
            summary = result[0]['generated_text']
            # Extract only the summary part (after the prompt)
            if "Summary in bullet points:" in summary:
                summary = summary.split("Summary in bullet points:")[-1].strip()
            
            # Format as bullet points if not already
            if not summary.startswith("•") and not summary.startswith("-"):
                lines = summary.split("\n")
                formatted_lines = []
                for line in lines:
                    line = line.strip()
                    if line:
                        if not line.startswith(("•", "-", "*")):
                            formatted_lines.append(f"• {line}")
                        else:
                            formatted_lines.append(line)
                summary = "\n".join(formatted_lines)
            
            return summary
        except Exception as e:
            return f"Error generating summary: {str(e)}"
    
    def generate_answer(self, question: str, context_chunks: List[Dict]) -> str:
        """
        Generate an answer to a question using RAG
        
        Args:
            question: Question to answer
            context_chunks: Relevant context chunks from vector store
            
        Returns:
            Answer text
        """
        # Combine context chunks
        context = "\n\n".join([chunk["content"] for chunk in context_chunks])
        
        prompt = f"""Based on the following context, answer the question. If the answer is not in the context, say so.

Context:
{context[:2000]}

Question: {question}

Answer:
"""
        
        try:
            result = self.generator(
                prompt,
                max_new_tokens=MAX_NEW_TOKENS,
                temperature=TEMPERATURE,
                top_p=TOP_P,
                do_sample=True,
                num_return_sequences=1
            )
            
            answer = result[0]['generated_text']
            # Extract only the answer part
            if "Answer:" in answer:
                answer = answer.split("Answer:")[-1].strip()
            
            return answer
        except Exception as e:
            return f"Error generating answer: {str(e)}"
    
    def generate_questions(self, context: str, num_questions: int = 5) -> List[str]:
        """
        Generate questions about the content
        
        Args:
            context: Content to generate questions about
            num_questions: Number of questions to generate
            
        Returns:
            List of questions
        """
        prompt = f"""Based on the following content, generate {num_questions} relevant questions:

{context[:2000]}

Questions:
"""
        
        try:
            result = self.generator(
                prompt,
                max_new_tokens=MAX_NEW_TOKENS,
                temperature=TEMPERATURE,
                top_p=TOP_P,
                do_sample=True,
                num_return_sequences=1
            )
            
            questions_text = result[0]['generated_text']
            # Extract questions
            if "Questions:" in questions_text:
                questions_text = questions_text.split("Questions:")[-1].strip()
            
            # Parse questions
            questions = []
            for line in questions_text.split("\n"):
                line = line.strip()
                if line and (line[0].isdigit() or line.startswith(("Q", "?", "-", "•"))):
                    # Clean up question
                    question = line.lstrip("0123456789. )-•Q? ").strip()
                    if question and question.endswith("?"):
                        questions.append(question)
                    elif question:
                        questions.append(question + "?")
            
            return questions[:num_questions]
        except Exception as e:
            return [f"Error generating questions: {str(e)}"]

