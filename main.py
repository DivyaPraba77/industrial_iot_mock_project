# Main entry point for the Industrial IoT Mock Project

import logging

def setup_logging():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def main():
    try:
        logging.info("Welcome to the Industrial IoT Mock Project")
        # Initialize simulation components here
        logging.info("Simulation components initialized successfully.")
        # Simulate interaction
        logging.info("Starting simulation...")
        # More detailed logging can be added here as needed
    except KeyboardInterrupt:
        logging.warning("Program interrupted by user.")
    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    setup_logging()
    main()