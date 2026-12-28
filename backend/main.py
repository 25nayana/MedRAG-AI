"""
Main entry point for HaleAI Medical Chatbot
Professional CLI interface with improved user experience
"""
import sys
import logging
from pathlib import Path
from typing import Optional

from chatbot import HaleAI
from config import Config

# Setup logging
logging.basicConfig(
    level=getattr(logging, Config.LOG_LEVEL),
    format=Config.LOG_FORMAT
)
logger = logging.getLogger(__name__)


class HaleAICLI:
    """Command-line interface for HaleAI"""

    def __init__(self):
        self.chatbot: Optional[HaleAI] = None

    def print_banner(self):
        """Print application banner"""
        print("\n" + "=" * 70)
        print("ðŸ¥ HaleAI Medical Chatbot")
        print("   Powered by Google Gemini & RAG Technology")
        print("=" * 70)
        print(f"Model: {Config.GEMINI_MODEL}")
        print(f"Vector Store: Pinecone ({Config.PINECONE_INDEX_NAME})")
        print("=" * 70 + "\n")

    def print_menu(self):
        """Print main menu"""
        print("\nðŸ“‹ Main Menu")
        print("-" * 70)
        print("1. ðŸš€ Setup Knowledge Base (First-time setup)")
        print("2. ðŸ’¬ Start Interactive Chat")
        print("3. â“ Single Query Mode")
        print("4. ðŸ§ª Run Test Queries")
        print("5. ðŸ” Test Knowledge Base Connection")
        print("6. â„¹ï¸  System Information")
        print("7. ðŸšª Exit")
        print("-" * 70)

    def setup_knowledge_base(self):
        """Setup mode: Process documents and create knowledge base"""
        print("\n" + "=" * 70)
        print("ðŸ”§ KNOWLEDGE BASE SETUP")
        print("=" * 70)
        print("\nThis will:")
        print("  1. Process medical documents from the data directory")
        print("  2. Create embeddings for all content")
        print("  3. Upload to Pinecone vector database")
        print("\nâš ï¸  This only needs to be run once or when updating documents.")
        print(f"ðŸ“ Data directory: {Config.DATA_DIR}")

        # Check if data directory exists
        if not Config.DATA_DIR.exists():
            print(f"\nâŒ Error: Data directory not found: {Config.DATA_DIR}")
            print("   Please create the directory and add your medical documents.")
            return

        # Check for PDF files
        pdf_files = list(Config.DATA_DIR.glob("*.pdf"))
        if not pdf_files:
            print(f"\nâŒ Error: No PDF files found in {Config.DATA_DIR}")
            print("   Please add medical documents to process.")
            return

        print(f"\nðŸ“„ Found {len(pdf_files)} PDF file(s):")
        for pdf in pdf_files:
            print(f"   - {pdf.name}")

        # Confirm setup
        print("\n" + "-" * 70)
        confirm = input("Continue with setup? (yes/no): ").strip().lower()

        if confirm != 'yes':
            print("Setup cancelled.")
            return

        try:
            print("\nâ³ Initializing chatbot...")
            self.chatbot = HaleAI()

            print("\nðŸ“š Processing documents...")
            self.chatbot.setup_knowledge_base(str(Config.DATA_DIR))

            print("\n" + "=" * 70)
            print("âœ… Setup Complete!")
            print("=" * 70)
            print("You can now use the chatbot in normal mode (Option 2).\n")

        except Exception as e:
            logger.error(f"Setup failed: {str(e)}", exc_info=True)
            print(f"\nâŒ Setup failed: {str(e)}")
            print("Please check the logs for details.")

    def start_chat(self):
        """Interactive chat mode"""
        try:
            if self.chatbot is None:
                print("\nâ³ Initializing chatbot...")
                self.chatbot = HaleAI()
                self.chatbot.connect()

            self.chatbot.chat()

        except Exception as e:
            logger.error(f"Chat failed: {str(e)}", exc_info=True)
            print(f"\nâŒ Failed to start chat: {str(e)}")
            print("Please ensure the knowledge base is set up (Option 1).")

    def single_query(self):
        """Single query mode"""
        try:
            if self.chatbot is None:
                print("\nâ³ Initializing chatbot...")
                self.chatbot = HaleAI()
                self.chatbot.connect()

            print("\n" + "=" * 70)
            print("â“ Single Query Mode")
            print("=" * 70)

            question = input("\nðŸ’¬ Enter your medical question: ").strip()

            if not question:
                print("No question provided.")
                return

            print("\nðŸ¤” Processing your question...")
            response = self.chatbot.query(question)

            print("\n" + "=" * 70)
            print("ðŸ¥ Dr. Hale's Response")
            print("=" * 70)
            print(f"\n{response['answer']}\n")

            if response["status"] == "success":
                print("-" * 70)
                print(f"ðŸ“š Sources: {response['num_sources']} medical references")
                print(f"â±ï¸  Processing time: {response['metadata']['processing_time']}")
                print(f"ðŸ¤– Model: {response['metadata']['model']}")

                # Show sources
                show_sources = input("\nðŸ“– Show detailed sources? (yes/no): ").strip().lower()
                if show_sources == 'yes':
                    print("\n" + "=" * 70)
                    print("ðŸ“š Detailed Sources")
                    print("=" * 70)
                    for i, doc in enumerate(response['sources'], 1):
                        print(f"\n[Source {i}]")
                        print(f"Page: {doc.metadata.get('page', 'N/A')}")
                        print(f"Content: {doc.page_content[:200]}...")
                        print("-" * 70)

            print()

        except Exception as e:
            logger.error(f"Query failed: {str(e)}", exc_info=True)
            print(f"\nâŒ Query failed: {str(e)}")

    def run_tests(self):
        """Test mode with predefined queries"""
        try:
            if self.chatbot is None:
                print("\nâ³ Initializing chatbot...")
                self.chatbot = HaleAI()
                self.chatbot.connect()

            print("\n" + "=" * 70)
            print("ðŸ§ª Test Mode - Running Predefined Queries")
            print("=" * 70)

            test_questions = [
                "What is diabetes and what are its symptoms?",
                "How is high blood pressure treated?",
                "What are the common side effects of antibiotics?",
                "What should I do if I have chest pain?",
                "How can I prevent the flu?"
            ]

            print(f"\nðŸ“ Running {len(test_questions)} test queries...\n")

            results = self.chatbot.batch_query(test_questions)

            # Print summary
            print("\n" + "=" * 70)
            print("ðŸ“Š Test Results Summary")
            print("=" * 70)

            success_count = sum(1 for r in results if r['status'] == 'success')

            for i, (question, result) in enumerate(zip(test_questions, results), 1):
                status_icon = "âœ…" if result['status'] == 'success' else "âŒ"
                print(f"\n{status_icon} Test {i}/{len(test_questions)}")
                print(f"Q: {question}")
                print(f"Status: {result['status']}")
                print(f"Sources: {result['num_sources']}")
                if result['status'] == 'success':
                    print(f"Time: {result['metadata']['processing_time']}")
                print(f"Answer: {result['answer'][:150]}...")
                print("-" * 70)

            print(f"\nâœ… Tests passed: {success_count}/{len(test_questions)}")
            print()

        except Exception as e:
            logger.error(f"Tests failed: {str(e)}", exc_info=True)
            print(f"\nâŒ Tests failed: {str(e)}")

    def test_connection(self):
        """Test knowledge base connection"""
        try:
            print("\nâ³ Testing connections...")

            if self.chatbot is None:
                self.chatbot = HaleAI()

            print("\nâœ… Gemini API: Connected")

            self.chatbot.connect()
            print("âœ… Pinecone Vector Store: Connected")

            # Test retrieval
            test_query = "medical information"
            docs = self.chatbot.vector_store.retrieve_documents(test_query)
            print(f"âœ… Document Retrieval: Working ({len(docs)} documents found)")

            print("\nðŸŽ‰ All systems operational!\n")

        except Exception as e:
            logger.error(f"Connection test failed: {str(e)}", exc_info=True)
            print(f"\nâŒ Connection test failed: {str(e)}\n")

    def show_system_info(self):
        """Display system information"""
        print("\n" + "=" * 70)
        print("â„¹ï¸  System Information")
        print("=" * 70)
        print(f"\nðŸ¤– AI Model:")
        print(f"   Name: {Config.GEMINI_MODEL}")
        print(f"   Temperature: {Config.GEMINI_TEMPERATURE}")
        print(f"   Max Tokens: {Config.GEMINI_MAX_OUTPUT_TOKENS}")
        print(f"\nðŸ“Š Vector Store:")
        print(f"   Provider: Pinecone")
        print(f"   Index: {Config.PINECONE_INDEX_NAME}")
        print(f"   Dimension: {Config.PINECONE_DIMENSION}")
        print(f"   Region: {Config.PINECONE_REGION}")
        print(f"\nðŸ” Embeddings:")
        print(f"   Model: {Config.EMBEDDING_MODEL}")
        print(f"\nâš™ï¸  RAG Configuration:")
        print(f"   Initial Retrieval: {Config.RETRIEVER_K} documents")
        print(f"   After Reranking: {Config.RERANK_TOP_K} documents")
        print(f"   Chunk Size: {Config.CHUNK_SIZE} characters")
        print(f"   Chunk Overlap: {Config.CHUNK_OVERLAP} characters")
        print(f"\nðŸ“ Data:")
        print(f"   Directory: {Config.DATA_DIR}")
        print("=" * 70 + "\n")

    def run(self):
        """Main application loop"""
        self.print_banner()

        while True:
            try:
                self.print_menu()
                choice = input("\nðŸ”¹ Enter your choice (1-7): ").strip()

                if choice == '1':
                    self.setup_knowledge_base()
                elif choice == '2':
                    self.start_chat()
                elif choice == '3':
                    self.single_query()
                elif choice == '4':
                    self.run_tests()
                elif choice == '5':
                    self.test_connection()
                elif choice == '6':
                    self.show_system_info()
                elif choice == '7':
                    print("\nðŸ‘‹ Thank you for using HaleAI. Stay healthy!")
                    break
                else:
                    print("\nâŒ Invalid choice. Please enter 1-7.")

            except KeyboardInterrupt:
                print("\n\nðŸ‘‹ Goodbye!")
                break
            except Exception as e:
                logger.error(f"Unexpected error: {str(e)}", exc_info=True)
                print(f"\nâŒ An error occurred: {str(e)}")


def main():
    """Entry point"""
    try:
        cli = HaleAICLI()
        cli.run()
    except Exception as e:
        logger.error(f"Application failed: {str(e)}", exc_info=True)
        print(f"\nâŒ Application failed to start: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
