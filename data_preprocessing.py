"""
Data Preprocessing Module for Movie Recommendation System

WHAT IS PREPROCESSING?
Preprocessing means cleaning up and standardizing data before using it.
Think of it like washing vegetables before cooking - you remove dirt and make
everything consistent so it's ready to use!

WHY DO WE NEED THIS?
- Consistency: "die hard" and "Die Hard" become the same thing
- Clean data: Removes extra spaces and fixes formatting
- Prevents errors: Makes sure data is in the format we expect
- Logging: We can track preprocessing issues to improve the system

This module provides data normalization and cleaning functionality
to ensure consistent data format before processing. It supports both single rating
preprocessing and batch preprocessing for processing multiple ratings at once.
"""

from typing import Dict, List, Tuple
import logging


class DataPreprocessor:
    """
    Preprocesses rating data to normalize and clean input.
    
    WHAT IT DOES:
    This class cleans up and standardizes data so it's ready to use.
    It's like a cleaning service that makes everything neat and consistent!
    
    WHAT IT DOES:
    - Trims whitespace: Removes extra spaces at the start/end ("  sarah  " → "sarah")
    - Normalizes movie names: Converts to title case ("die hard" → "Die Hard")
    - Fixes spacing: Removes extra spaces in the middle ("die  hard" → "Die Hard")
    - Ensures rating is integer: Makes sure rating is a number, not text
    - Normalizes ratings: Ensures rating is 0 or 1 (validates and converts)
    
    FEATURES:
    - Single rating preprocessing: Clean one rating at a time
    - Batch preprocessing: Clean multiple ratings at once (useful for bulk imports)
    - Logging: Records preprocessing issues for debugging and monitoring
    - Safe: Doesn't modify original data (creates a copy)
    - Handles edge cases: Missing fields, wrong types, invalid values
    
    EXAMPLE (Single Rating):
        preprocessor = DataPreprocessor()
        messy_data = {
            "user_id": "  sarah  ",
            "movie_name": "die  hard",
            "rating": "1"
        }
        clean_data = preprocessor.preprocess_rating(messy_data)
        # Result: {"user_id": "sarah", "movie_name": "Die Hard", "rating": 1}
    
    EXAMPLE (Batch Preprocessing):
        preprocessor = DataPreprocessor()
        ratings = [
            {"user_id": "  sarah  ", "movie_name": "die  hard", "rating": "1"},
            {"user_id": "john", "movie_name": "the matrix", "rating": 0},
            {"user_id": "  bob  ", "movie_name": "titanic  ", "rating": "0"}
        ]
        processed_ratings = preprocessor.preprocess_batch(ratings)
        # All ratings are cleaned and normalized
    """
    
    def __init__(self):
        """
        Initialize the DataPreprocessor.
        
        WHAT THIS DOES:
        Sets up the preprocessor when you create it. Think of it as turning on
        the cleaning equipment before starting work.
        
        WHAT IT SETS UP:
        - Logger: A tool for recording preprocessing issues (like a notebook
          for tracking what was cleaned)
        
        EXAMPLE:
            preprocessor = DataPreprocessor()  # This calls __init__ automatically
        """
        # Set up logging - this helps us track preprocessing issues
        # Logging is like keeping a record of what was cleaned
        self.logger = logging.getLogger(__name__)
    
    def normalize_rating(self, rating) -> int:
        """
        Normalize and validate a rating value.
        
        WHAT THIS DOES:
        Takes a rating (could be string, int, or invalid) and makes sure it's
        a valid integer (0 or 1). It's like a quality checker for ratings!
        
        HOW IT WORKS:
        1. If rating is a string like "1", converts it to integer 1
        2. If rating is already an integer, checks if it's 0 or 1
        3. If rating is invalid (like 5 or "abc"), logs a warning and raises ValueError
        
        Args:
            rating: The rating value - could be:
                - int: 0 or 1 (valid)
                - str: "0" or "1" (will be converted)
                - Anything else: Invalid (will raise error)
        
        Returns:
            int: The normalized rating value (0 or 1)
            
        Raises:
            ValueError: If rating cannot be converted to 0 or 1
            
        EXAMPLE:
            preprocessor = DataPreprocessor()
            
            # Valid integer
            rating = preprocessor.normalize_rating(1)
            # Result: 1
            
            # Valid string
            rating = preprocessor.normalize_rating("0")
            # Result: 0
            
            # Invalid - will raise ValueError
            rating = preprocessor.normalize_rating(5)
            # Raises: ValueError("Rating must be 0 or 1, got 5")
        """
        # First, try to convert to integer if it's a string
        if isinstance(rating, str):
            try:
                # Try to convert string to integer: "1" → 1
                rating = int(rating)
            except ValueError:
                # Can't convert (like "abc")
                error_msg = f"Cannot convert rating '{rating}' to integer"
                self.logger.warning(error_msg)
                raise ValueError(f"Rating must be 0 or 1, got '{rating}'")
        
        # Now check if it's a valid integer
        if not isinstance(rating, int):
            # Not an integer or string that can become integer
            error_msg = f"Rating must be integer, got {type(rating).__name__}"
            self.logger.warning(error_msg)
            raise ValueError(f"Rating must be 0 or 1, got {rating}")
        
        # Check if it's 0 or 1 (the only valid values)
        if rating not in [0, 1]:
            error_msg = f"Invalid rating value: {rating} (must be 0 or 1)"
            self.logger.warning(error_msg)
            raise ValueError(f"Rating must be 0 or 1, got {rating}")
        
        # Rating is valid!
        return rating
    
    def preprocess_rating(self, rating_data: Dict) -> Dict:
        """
        Preprocess and normalize a single rating entry.
        
        WHAT THIS DOES:
        Takes messy or inconsistent data and makes it clean and standardized.
        It's like organizing a messy room - everything ends up in the right place!
        
        HOW IT WORKS:
        1. Creates a copy of the data (doesn't modify original)
        2. Trims whitespace from user_id
        3. Normalizes movie_name (trim, remove extra spaces, title case)
        4. Normalizes rating (convert to int, validate 0 or 1)
        
        SAFETY:
        - Checks if fields exist before processing (won't crash if missing)
        - Creates a copy so original data isn't modified
        - Handles type conversions safely
        
        Args:
            rating_data: A dictionary containing the raw (uncleaned) data:
                - user_id: str - User identifier (might have extra spaces)
                - movie_name: str - Name of the movie (might be lowercase or have extra spaces)
                - rating: int or str - Rating value (0 or 1, might be a string like "1")
        
        Returns:
            A new dictionary with cleaned and normalized data:
                - user_id: str - User identifier with spaces trimmed
                - movie_name: str - Movie name in title case with extra spaces removed
                  Example: "die  hard" becomes "Die Hard"
                - rating: int - Rating as an integer (0 or 1)
                
        EXAMPLE:
            preprocessor = DataPreprocessor()
            
            # Input: messy data from user
            messy = {
                "user_id": "  sarah  ",
                "movie_name": "die  hard  ",
                "rating": "1"
            }
            
            # After preprocessing
            clean = preprocessor.preprocess_rating(messy)
            # Result: {
            #     "user_id": "sarah",
            #     "movie_name": "Die Hard",
            #     "rating": 1
            # }
            
        NOTE:
        - "title case" means first letter of each word is uppercase
        - Extra spaces are removed (multiple spaces become one)
        - String numbers like "1" are converted to actual integers
        - Original data is not modified (safe to use)
        """
        # Create a copy of the data so we don't modify the original
        # This is important - we want to keep the original data unchanged!
        processed = rating_data.copy()
        
        # Preprocess user_id: trim whitespace (remove spaces at start/end)
        # Example: "  sarah  " becomes "sarah"
        if "user_id" in processed:
            # Convert to string (in case it's not), then remove leading/trailing spaces
            processed["user_id"] = str(processed["user_id"]).strip()
        else:
            # Field is missing - log it but don't crash
            self.logger.warning("user_id field missing in rating_data")
        
        # Preprocess movie_name: trim and normalize to title case
        # Example: "die  hard  " becomes "Die Hard"
        if "movie_name" in processed:
            # Step 1: Convert to string and remove leading/trailing spaces
            movie_name = str(processed["movie_name"]).strip()
            # Step 2: Split by spaces, then join with single spaces
            # This removes extra spaces in the middle: "die  hard" → ["die", "hard"] → "die hard"
            movie_name = " ".join(movie_name.split())
            # Step 3: Convert to title case (first letter of each word uppercase)
            # "die hard" becomes "Die Hard"
            processed["movie_name"] = movie_name.title()
        else:
            # Field is missing - log it but don't crash
            self.logger.warning("movie_name field missing in rating_data")
        
        # Preprocess rating: normalize and validate
        # Example: "1" (string) becomes 1 (integer), and validates it's 0 or 1
        if "rating" in processed:
            try:
                # Use normalize_rating to handle conversion and validation
                processed["rating"] = self.normalize_rating(processed["rating"])
            except ValueError as e:
                # If normalization fails, log the error
                self.logger.error(f"Failed to normalize rating: {e}")
                # Re-raise the error so caller knows something went wrong
                raise
        else:
            # Field is missing - log it but don't crash
            self.logger.warning("rating field missing in rating_data")
        
        # Return the cleaned and normalized data
        return processed
    
    def preprocess_batch(self, data_list: List[Dict]) -> Tuple[List[Dict], List[Dict]]:
        """
        Preprocess a batch (multiple) of ratings at once.
        
        WHAT THIS DOES:
        Takes a list of ratings and cleans each one. Separates them into two groups:
        - Successfully processed ratings: These are cleaned and ready to use
        - Failed ratings: These had problems during preprocessing (with error messages attached)
        
        WHY USE BATCH PREPROCESSING?
        - Faster: Clean many ratings at once instead of one at a time
        - Useful for bulk imports: When importing many ratings from a file
        - Better organization: All successful data together, all failed data together
        
        HOW IT WORKS:
        1. Goes through each rating in the list
        2. Preprocesses each one using preprocess_rating()
        3. If successful: adds to processed_data list
        4. If failed: adds to failed_data list with error message attached
        
        Args:
            data_list: A list of dictionaries, where each dictionary is a rating:
                [
                    {"user_id": "sarah", "movie_name": "Die Hard", "rating": 1},
                    {"user_id": "john", "movie_name": "The Matrix", "rating": 0},
                    ...
                ]
        
        Returns:
            A tuple containing two lists:
                - processed_data: List[Dict] - All ratings that were successfully preprocessed
                - failed_data: List[Dict] - All ratings that failed preprocessing
                  Each failed item has a "_preprocessing_error" field added with the error message
                
        EXAMPLE:
            preprocessor = DataPreprocessor()
            
            # List of ratings to preprocess
            ratings = [
                {"user_id": "  sarah  ", "movie_name": "die  hard", "rating": "1"},  # Good!
                {"user_id": "john", "movie_name": "the matrix", "rating": 0},         # Good!
                {"user_id": "bob", "movie_name": "Titanic", "rating": 5}             # Bad - invalid rating
            ]
            
            processed_data, failed_data = preprocessor.preprocess_batch(ratings)
            
            # processed_data will contain:
            # [
            #     {"user_id": "sarah", "movie_name": "Die Hard", "rating": 1},
            #     {"user_id": "john", "movie_name": "The Matrix", "rating": 0}
            # ]
            
            # failed_data will contain:
            # [
            #     {
            #         "user_id": "bob",
            #         "movie_name": "Titanic",
            #         "rating": 5,
            #         "_preprocessing_error": "Rating must be 0 or 1, got 5"
            #     }
            # ]
            
        NOTE:
        Failed items have "_preprocessing_error" added to them. This is a special field
        (starting with underscore) that contains the error message. This way
        you can see what went wrong with each failed rating!
        """
        # Create two empty lists to store results
        processed_data = []  # Will hold all successfully preprocessed ratings
        failed_data = []     # Will hold all ratings that failed preprocessing
        
        # Go through each rating in the list
        # Think of it like cleaning each item in a pile
        for item in data_list:
            try:
                # Try to preprocess this single rating
                processed_item = self.preprocess_rating(item)
                # Success! Add it to the processed list
                processed_data.append(processed_item)
            except (ValueError, KeyError, TypeError) as e:
                # Something went wrong during preprocessing
                # Make a copy of the item (so we don't modify the original)
                failed_item = item.copy()
                # Attach the error message to this item
                # The "_preprocessing_error" field will contain the error
                failed_item["_preprocessing_error"] = str(e)
                # Add it to the failed list
                failed_data.append(failed_item)
                
                # Log the preprocessing failure for debugging
                # This helps us track what kinds of errors are happening
                self.logger.warning(f"Preprocessing failed for item: {e}")
        
        # Return both lists: successfully processed ratings and failed ratings (with errors)
        return processed_data, failed_data
