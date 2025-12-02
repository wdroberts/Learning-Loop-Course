"""
Data Validation Module for Movie Recommendation System

WHAT IS VALIDATION?
Validation means checking if data is correct and complete before using it.
Think of it like checking your homework before turning it in - you want to make
sure all the answers are there and make sense!

WHY DO WE NEED THIS?
- Prevents errors: If someone sends bad data, we catch it early
- Protects the system: Invalid data can cause crashes or wrong results
- Better user experience: We can tell users exactly what's wrong with their input
- Logging: We can track validation failures to improve the system

This module provides validation functionality for rating data to ensure
data quality and prevent invalid submissions. It supports both single rating
validation and batch validation for processing multiple ratings at once.
"""

from typing import Dict, List, Tuple
import logging


class DataValidator:
    """
    Validates rating data before processing.
    
    WHAT IT DOES:
    This class checks if the data you're trying to submit is valid (correct).
    It's like a security guard checking IDs before letting people in.
    
    WHAT IT CHECKS:
    - user_id: Must be a non-empty string (can't be blank, just spaces, or a number)
    - movie_name: Must be a non-empty string (can't be blank or just spaces)
    - rating: Must be either 0 (dislike) or 1 (like) - nothing else allowed
    
    FEATURES:
    - Single rating validation: Check one rating at a time
    - Batch validation: Check multiple ratings at once (useful for bulk imports)
    - Logging: Records validation failures for debugging and monitoring
    - Detailed error messages: Tells you exactly what's wrong and what value was received
    
    EXAMPLE (Single Rating):
        validator = DataValidator()
        data = {"user_id": "sarah", "movie_name": "Die Hard", "rating": 1}
        is_valid, errors = validator.validate_rating(data)
        # is_valid = True, errors = [] (empty list means no errors!)
        
        bad_data = {"user_id": "", "movie_name": "Die Hard", "rating": 5}
        is_valid, errors = validator.validate_rating(bad_data)
        # is_valid = False, errors = ["user_id cannot be empty...", "rating must be 0 or 1, got 5"]
    
    EXAMPLE (Batch Validation):
        validator = DataValidator()
        ratings = [
            {"user_id": "sarah", "movie_name": "Die Hard", "rating": 1},
            {"user_id": "john", "movie_name": "The Matrix", "rating": 0},
            {"user_id": "", "movie_name": "Titanic", "rating": 1}  # Invalid!
        ]
        valid_data, invalid_data = validator.validate_batch(ratings)
        # valid_data = [first two ratings]
        # invalid_data = [third rating with "_validation_errors" attached]
    """
    
    def __init__(self):
        """
        Initialize the DataValidator.
        
        WHAT THIS DOES:
        Sets up the validator when you create it. Think of it as turning on
        the security guard's equipment before they start checking IDs.
        
        WHAT IT SETS UP:
        - Logger: A tool for recording validation failures (like a notebook
          for the security guard to write down problems)
        
        EXAMPLE:
            validator = DataValidator()  # This calls __init__ automatically
        """
        # Set up logging - this helps us track validation failures
        # Logging is like keeping a record of what went wrong
        self.logger = logging.getLogger(__name__)
    
    def validate_rating(self, rating_data: Dict) -> Tuple[bool, List[str]]:
        """
        Validate a single rating entry for completeness and correctness.
        
        WHAT THIS DOES:
        Checks if one rating has all required fields and if they're the right type.
        Returns two things: whether it's valid (True/False) and a list of any errors found.
        
        HOW IT WORKS:
        1. First checks if all required fields exist (user_id, movie_name, rating)
        2. If any are missing, returns immediately (early exit - saves time!)
        3. Then checks if each field is the correct type (string for user_id/movie_name, int for rating)
        4. Checks if strings are not just empty spaces
        5. Checks if rating is 0 or 1 (not 2, 3, or anything else)
        
        WHAT IS A TUPLE?
        A tuple is like a list, but you can't change it after creating it.
        Example: (True, ["error1", "error2"]) - first item is True/False, second is list of errors.
        
        Args:
            rating_data: A dictionary (like a box with labeled compartments) containing:
                - user_id: str - The user's identifier (like "sarah" or "john")
                - movie_name: str - The name of the movie (like "Die Hard")
                - rating: int - The rating value: 0 = dislike, 1 = like
        
        Returns:
            A tuple (pair) containing two things:
                - is_valid: bool - True if everything is correct, False if there are problems
                - errors: List[str] - A list of error messages. Empty list [] means no errors!
                
        EXAMPLE (Good Data):
            good_data = {
                "user_id": "sarah",
                "movie_name": "Die Hard",
                "rating": 1
            }
            is_valid, errors = validator.validate_rating(good_data)
            # Result: is_valid = True, errors = []
        
        EXAMPLE (Bad Data - Missing Field):
            bad_data = {
                "movie_name": "Die Hard",
                "rating": 1
                # Missing user_id!
            }
            is_valid, errors = validator.validate_rating(bad_data)
            # Result: is_valid = False, errors = ["Missing required field: user_id"]
        
        EXAMPLE (Bad Data - Wrong Type):
            bad_data = {
                "user_id": 123,  # Should be a string, not a number!
                "movie_name": "Die Hard",
                "rating": 1
            }
            is_valid, errors = validator.validate_rating(bad_data)
            # Result: is_valid = False, errors = ["user_id must be a string"]
        
        EXAMPLE (Bad Data - Invalid Rating):
            bad_data = {
                "user_id": "sarah",
                "movie_name": "Die Hard",
                "rating": 5  # Should be 0 or 1, not 5!
            }
            is_valid, errors = validator.validate_rating(bad_data)
            # Result: is_valid = False, errors = ["rating must be 0 or 1, got 5"]
        """
        # Start with an empty list of errors
        # We'll add error messages here if we find any problems
        errors = []
        
        # STEP 1: Check if all required fields exist
        # This is like checking if someone brought all their documents
        # We check this FIRST because if fields are missing, there's no point
        # checking their types or values
        required_fields = ["user_id", "movie_name", "rating"]
        for field in required_fields:
            if field not in rating_data:
                errors.append(f"Missing required field: {field}")
        
        # EARLY EXIT: If we're missing required fields, return immediately
        # This saves time - no need to check types if fields don't exist!
        if errors:
            return False, errors
        
        # STEP 2: Type validation
        # Now that we know all fields exist, check if they're the right type
        
        # Validate user_id: Must be a string (text), not a number or something else
        if not isinstance(rating_data["user_id"], str):
            errors.append("user_id must be a string")
        # Also check if it's not just empty spaces (like "   ")
        elif not rating_data["user_id"].strip():
            errors.append("user_id cannot be empty or whitespace only")
        
        # Validate movie_name: Must be a string
        if not isinstance(rating_data["movie_name"], str):
            errors.append("movie_name must be a string")
        # Also check if it's not just empty spaces
        elif not rating_data["movie_name"].strip():
            errors.append("movie_name cannot be empty or whitespace only")
        
        # STEP 3: Rating value validation
        # Check if rating is the right type and the right value
        rating = rating_data["rating"]
        
        # Must be an integer (whole number like 0, 1, 2, not 1.5 or "1")
        if not isinstance(rating, int):
            errors.append("rating must be an integer")
        # Must be exactly 0 or 1 - nothing else allowed!
        elif rating not in [0, 1]:
            # Include the actual value received in the error message
            # This helps users understand what went wrong
            errors.append(f"rating must be 0 or 1, got {rating}")
        
        # If errors list is empty (length is 0), then data is valid!
        is_valid = len(errors) == 0
        # Return both: whether it's valid, and the list of errors (if any)
        return is_valid, errors
    
    def validate_batch(self, data_list: List[Dict]) -> Tuple[List[Dict], List[Dict]]:
        """
        Validate a batch (multiple) of ratings at once.
        
        WHAT THIS DOES:
        Takes a list of ratings and checks each one. Separates them into two groups:
        - Valid ratings: These are good and ready to use
        - Invalid ratings: These have problems (with error messages attached)
        
        WHY USE BATCH VALIDATION?
        - Faster: Check many ratings at once instead of one at a time
        - Useful for bulk imports: When importing many ratings from a file
        - Better organization: All valid data together, all invalid data together
        
        HOW IT WORKS:
        1. Goes through each rating in the list
        2. Validates each one using validate_rating()
        3. If valid: adds to valid_data list
        4. If invalid: adds to invalid_data list with error messages attached
        
        Args:
            data_list: A list of dictionaries, where each dictionary is a rating:
                [
                    {"user_id": "sarah", "movie_name": "Die Hard", "rating": 1},
                    {"user_id": "john", "movie_name": "The Matrix", "rating": 0},
                    ...
                ]
        
        Returns:
            A tuple containing two lists:
                - valid_data: List[Dict] - All ratings that passed validation
                - invalid_data: List[Dict] - All ratings that failed validation
                  Each invalid item has a "_validation_errors" field added with the error messages
                
        EXAMPLE:
            validator = DataValidator()
            
            # List of ratings to validate
            ratings = [
                {"user_id": "sarah", "movie_name": "Die Hard", "rating": 1},      # Good!
                {"user_id": "john", "movie_name": "The Matrix", "rating": 0},       # Good!
                {"user_id": "", "movie_name": "Titanic", "rating": 1},             # Bad - empty user_id
                {"user_id": "bob", "movie_name": "Star Wars", "rating": 5}         # Bad - invalid rating
            ]
            
            valid_data, invalid_data = validator.validate_batch(ratings)
            
            # valid_data will contain:
            # [
            #     {"user_id": "sarah", "movie_name": "Die Hard", "rating": 1},
            #     {"user_id": "john", "movie_name": "The Matrix", "rating": 0}
            # ]
            
            # invalid_data will contain:
            # [
            #     {
            #         "user_id": "",
            #         "movie_name": "Titanic",
            #         "rating": 1,
            #         "_validation_errors": ["user_id cannot be empty or whitespace only"]
            #     },
            #     {
            #         "user_id": "bob",
            #         "movie_name": "Star Wars",
            #         "rating": 5,
            #         "_validation_errors": ["rating must be 0 or 1, got 5"]
            #     }
            # ]
            
        NOTE:
        Invalid items have "_validation_errors" added to them. This is a special field
        (starting with underscore) that contains the list of error messages. This way
        you can see what was wrong with each invalid rating!
        """
        # Create two empty lists to store results
        valid_data = []      # Will hold all valid (good) ratings
        invalid_data = []    # Will hold all invalid (bad) ratings
        
        # Go through each rating in the list
        # Think of it like checking each person in a line
        for item in data_list:
            # Validate this single rating
            is_valid, errors = self.validate_rating(item)
            
            if is_valid:
                # This rating is good! Add it to the valid list
                valid_data.append(item)
            else:
                # This rating has problems
                # Make a copy of the item (so we don't modify the original)
                invalid_item = item.copy()
                # Attach the error messages to this item
                # The "_validation_errors" field will contain the list of errors
                invalid_item["_validation_errors"] = errors
                # Add it to the invalid list
                invalid_data.append(invalid_item)
                
                # Log the validation failure for debugging
                # This helps us track what kinds of errors are happening
                self.logger.warning(f"Invalid data: {errors}")
        
        # Return both lists: valid ratings and invalid ratings (with errors)
        return valid_data, invalid_data
