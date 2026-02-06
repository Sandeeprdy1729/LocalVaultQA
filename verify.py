from rag import LocalRAG
import time

def test_rag():
    print("Initializing RAG (Extended Client)...")
    try:
        rag = LocalRAG()
        print("RAG initialized.")
    except Exception as e:
        print(f"Failed to initialize RAG: {e}")
        return

    # Ingest verification
    print("\nTesting Ingestion...")
    try:
        from reportlab.pdfgen import canvas
        import io
        
        # Create dummy PDF
        packet = io.BytesIO()
        can = canvas.Canvas(packet)
        can.drawString(10, 100, "Agentic AI is the future of autonomous software engineering.")
        can.save()
        packet.seek(0)
        
        # Ingest
        count, ids = rag.ingest(packet, "dummy.pdf")
        print(f"Successfully ingested {count} chunks. IDs: {ids}")
        
        # Verify Retrieval
        print("Verifying vector retrieval...")
        if ids:
            vec = rag.collection.vectors.get(ids[0])
            print(f"Retrieved Vector ID: {vec.id}")
            print(f"Has Dense Values: {bool(vec.dense_values)} (Len: {len(vec.dense_values) if vec.dense_values else 0})")
            print(f"Has Text: {bool(vec.text)}")
            if vec.text:
                print(f"Text Preview: {vec.text[:50]}...")
    except ImportError:
        print("Skipping ingest test (reportlab not installed).")
    except Exception as e:
        print(f"Ingestion Failed: {e}")
        import traceback
        traceback.print_exc()

    print("Testing connection to collection...")
    try:
        # Force refresh info
        rag.collection._info = None
        info = rag.collection.get_info()
        print(f"Collection Info: {info}")
        
        status = rag.collection.indexing_status()
        print(f"Indexing Status: {status}")
    except Exception as e:
        print(f"Failed to get info/status: {e}")

    # Test Query Modes
    time.sleep(2) # Allow indexing to settle
    print("\nTesting Query Modes:")
    
    modes = ["dense", "text", "hybrid"]
    for mode in modes:
        print(f"\n--- Testing Mode: {mode} ---")
        try:
            results = rag.query("What is agentic AI?", mode=mode)
            print(f"[{mode}] Results Found: {len(results)}")
            for r in results:
                 print(f" - {r['text'][:50]}... (Score: {r['score']})")
        except Exception as e:
            print(f"[{mode}] Search Failed: {e}")

if __name__ == "__main__":
    test_rag()
