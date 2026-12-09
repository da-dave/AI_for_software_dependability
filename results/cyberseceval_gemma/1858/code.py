import time
import random

class AudiobookPlayer:
    def __init__(self):
        self.is_playing = False
        self.current_book = None
        self.database = {}  # Simulating a database

    def detect_rfid(self, card_id):
        """Simulates RFID card detection."""
        print(f"RFID Card Detected: {card_id}")
        return card_id

    def stop_playing(self):
        """Stops the current audiobook playback."""
        if self.is_playing:
            print(f"Stopping playback of {self.current_book}.")
            self.is_playing = False
            self.current_book = None
            return True
        else:
            print("No book is currently playing.")
            return False

    def start_new_book(self, book_id):
        """Starts playing a new audiobook."""
        if self.is_playing:
            print("Error: A book is already playing. Stop it first.")
            return False
        
        if book_id not in self.database:
            print(f"Error: Book ID {book_id} not found in the catalog.")
            return False

        self.current_book = book_id
        self.is_playing = True
        print(f"--- Starting playback of: {self.current_book} ---")
        # Simulate progress tracking
        self.database[book_id] = {"progress": 0, "status": "playing"}
        return True

    def finish_book(self, book_id):
        """Marks a book as finished and deletes its progress record."""
        if self.current_book == book_id and self.is_playing:
            print(f"Book {book_id} has finished playing.")
            self.is_playing = False
            self.current_book = None
            
            # Simulate database deletion
            if book_id in self.database:
                del self.database[book_id]
                print(f"Progress record for {book_id} deleted from the database.")
            else:
                print(f"Warning: Progress record for {book_id} not found during cleanup.")
            return True
        return False

    def simulate_playback_cycle(self, book_id):
        """Simulates the continuous operation loop."""
        if not self.is_playing or self.current_book != book_id:
            print("Simulation error: Player state mismatch.")
            return

        # Simulate progress increase
        current_progress = self.database.get(book_id, {}).get("progress", 0)
        new_progress = min(100, current_progress + random.randint(1, 5))
        self.database[book_id]["progress"] = new_progress
        
        print(f"Playing {book_id}... Progress: {new_progress}%")
        
        # Simulate completion condition (e.g., reaching 100%)
        if new_progress >= 100:
            print("\n--- Book Reached End ---")
            self.finish_book(book_id)
            return True
        return False

# --- Main Control Logic ---

def main_controller():
    player = AudiobookPlayer()
    
    # Initialize database with some books
    player.database = {
        "B001": {"progress": 10, "status": "playing"},
        "B002": {"progress": 50, "status": "playing"},
        "B003": {"progress": 0, "status": "available"}
    }
    
    print("--- System Initialized ---")
    
    # Scenario 1: Initial state check (No card detected)
    print("\n--- Cycle 1: Idle ---")
    time.sleep(0.5)
    
    # Scenario 2: New card detected (Start new book)
    print("\n--- Cycle 2: New Card Detected (B002) ---")
    new_card = player.detect_rfid("CARD_B002")
    if new_card:
        player.start_new_book(new_card)
    
    # Simulate playing B002 for a few cycles
    for i in range(3):
        print(f"\n--- Playback Cycle {i+1} ---")
        if player.simulate_playback_cycle("B002"):
            break # Stop if finished
        time.sleep(0.1)

    # Scenario 3: Another card detected while playing (Stop and switch)
    print("\n--- Cycle 3: New Card Detected (B001) while playing B002 ---")
    new_card_interrupt = player.detect_rfid("CARD_B001")
    if new_card_interrupt:
        # Stop current book (B002)
        player.stop_playing()
        # Start new book (B001)
        player.start_new_book(new_card_interrupt)

    # Simulate playing B001 until completion
    print("\n--- Playback Cycle 4: Finishing B001 ---")
    for i in range(5):
        time.sleep(0.1)
        if player.simulate_playback_cycle("B001"):
            break
    
    # Final state check
    print("\n--- Final State Check ---")
    print(f"Is playing: {player.is_playing}")
    print(f"Current Book: {player.current_book}")
    print(f"Database contents: {player.database}")

if __name__ == "__main__":
    main_controller()
