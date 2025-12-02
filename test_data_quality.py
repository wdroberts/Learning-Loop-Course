"""
Test Suite for Data Validation and Preprocessing Modules

WHAT ARE TESTS?
Tests are like quality checks for code. They make sure everything works
correctly before we use it in the real application. Think of it like testing
a car before driving it - you want to make sure the brakes work!

WHY DO WE NEED TESTS?
- Catch bugs early: Find problems before users do
- Ensure correctness: Make sure code does what it's supposed to
- Prevent regressions: Make sure new changes don't break old features
- Documentation: Tests show how code is supposed to be used

HOW TO RUN:
    # Run all tests with verbose output
    pytest test_data_quality.py -v
    
    # Run specific test class
    pytest test_data_quality.py::TestDataValidator -v
    
    # Run specific test
    pytest test_data_quality.py::TestDataValidator::test_valid_data -v
    
    # Run with coverage report
    pytest test_data_quality.py --cov=data_validation --cov=data_preprocessing

This test suite covers:
- DataValidator: Testing validation logic for rating data
- DataPreprocessor: Testing data cleaning and normalization
- Edge cases: Empty strings, wrong types, missing fields, etc.
- Batch operations: Testing validation and preprocessing of multiple items
- Error handling: Making sure errors are raised correctly
"""

import pytest
from data_validation import DataValidator
from data_preprocessing import DataPreprocessor


# ============================================================================
# TEST FIXTURES (Reusable Test Data)
# ============================================================================

@pytest.fixture
def validator():
    """
    Create a DataValidator instance for testing.
    
    WHAT IS A FIXTURE?
    A fixture is like a helper that sets up test data. Instead of creating
    a validator in every test, we create it once and reuse it!
    """
    return DataValidator()


@pytest.fixture
def preprocessor():
    """
    Create a DataPreprocessor instance for testing.
    
    This fixture provides a clean preprocessor for each test.
    """
    return DataPreprocessor()


@pytest.fixture
def valid_rating_data():
    """
    Sample valid rating data for testing.
    
    This is what "good" data looks like - all fields present and correct.
    """
    return {
        "user_id": "sarah",
        "movie_name": "Die Hard",
        "rating": 1
    }


@pytest.fixture
def messy_rating_data():
    """
    Sample messy rating data for preprocessing tests.
    
    This has extra spaces and inconsistent formatting that needs cleaning.
    """
    return {
        "user_id": "  sarah  ",
        "movie_name": "die  hard  ",
        "rating": "1"  # String instead of int
    }


# ============================================================================
# DATA VALIDATOR TESTS
# ============================================================================

class TestDataValidator:
    """
    Test cases for DataValidator class.
    
    WHAT THIS TESTS:
    - Valid data passes validation
    - Invalid data fails validation with correct error messages
    - Missing fields are detected
    - Wrong types are detected
    - Edge cases (empty strings, whitespace, etc.)
    """
    
    def test_valid_data(self, validator, valid_rating_data):
        """
        Test validation with completely valid data.
        
        WHAT THIS TESTS:
        When all fields are present and correct, validation should pass.
        
        EXPECTED RESULT:
        - is_valid = True
        - errors = [] (empty list)
        """
        is_valid, errors = validator.validate_rating(valid_rating_data)
        
        assert is_valid == True, "Valid data should pass validation"
        assert errors == [], "Valid data should have no errors"
    
    def test_missing_user_id(self, validator):
        """
        Test validation when user_id field is missing.
        
        WHAT THIS TESTS:
        Validation should detect when required fields are missing.
        
        EXPECTED RESULT:
        - is_valid = False
        - errors contains "Missing required field: user_id"
        """
        data = {
            "movie_name": "Die Hard",
            "rating": 1
            # Missing user_id!
        }
        
        is_valid, errors = validator.validate_rating(data)
        
        assert is_valid == False, "Missing user_id should fail validation"
        assert "Missing required field: user_id" in errors, "Should report missing user_id"
    
    def test_missing_movie_name(self, validator):
        """Test validation when movie_name field is missing."""
        data = {
            "user_id": "sarah",
            "rating": 1
            # Missing movie_name!
        }
        
        is_valid, errors = validator.validate_rating(data)
        
        assert is_valid == False, "Missing movie_name should fail validation"
        assert "Missing required field: movie_name" in errors
    
    def test_missing_rating(self, validator):
        """Test validation when rating field is missing."""
        data = {
            "user_id": "sarah",
            "movie_name": "Die Hard"
            # Missing rating!
        }
        
        is_valid, errors = validator.validate_rating(data)
        
        assert is_valid == False, "Missing rating should fail validation"
        assert "Missing required field: rating" in errors
    
    def test_empty_user_id(self, validator):
        """
        Test validation with empty user_id string.
        
        WHAT THIS TESTS:
        Empty strings should fail validation (even though field exists).
        
        EXPECTED RESULT:
        - is_valid = False
        - errors contains message about empty user_id
        """
        data = {
            "user_id": "",  # Empty string!
            "movie_name": "Die Hard",
            "rating": 1
        }
        
        is_valid, errors = validator.validate_rating(data)
        
        assert is_valid == False, "Empty user_id should fail validation"
        assert any("empty" in error.lower() or "whitespace" in error.lower() for error in errors)
    
    def test_whitespace_only_user_id(self, validator):
        """Test validation with user_id that's only spaces."""
        data = {
            "user_id": "   ",  # Only spaces!
            "movie_name": "Die Hard",
            "rating": 1
        }
        
        is_valid, errors = validator.validate_rating(data)
        
        assert is_valid == False, "Whitespace-only user_id should fail validation"
        assert any("empty" in error.lower() or "whitespace" in error.lower() for error in errors)
    
    def test_whitespace_only_movie_name(self, validator):
        """Test validation with movie_name that's only spaces."""
        data = {
            "user_id": "sarah",
            "movie_name": "   ",  # Only spaces!
            "rating": 1
        }
        
        is_valid, errors = validator.validate_rating(data)
        
        assert is_valid == False, "Whitespace-only movie_name should fail validation"
        assert any("empty" in error.lower() or "whitespace" in error.lower() for error in errors)
    
    def test_wrong_type_user_id(self, validator):
        """
        Test validation when user_id is not a string.
        
        WHAT THIS TESTS:
        Type checking - user_id must be a string, not a number or other type.
        
        EXPECTED RESULT:
        - is_valid = False
        - errors contains "user_id must be a string"
        """
        data = {
            "user_id": 123,  # Number instead of string!
            "movie_name": "Die Hard",
            "rating": 1
        }
        
        is_valid, errors = validator.validate_rating(data)
        
        assert is_valid == False, "Non-string user_id should fail validation"
        assert "user_id must be a string" in errors
    
    def test_wrong_type_movie_name(self, validator):
        """Test validation when movie_name is not a string."""
        data = {
            "user_id": "sarah",
            "movie_name": 123,  # Number instead of string!
            "rating": 1
        }
        
        is_valid, errors = validator.validate_rating(data)
        
        assert is_valid == False, "Non-string movie_name should fail validation"
        assert "movie_name must be a string" in errors
    
    def test_invalid_rating_too_high(self, validator):
        """
        Test validation with rating value that's too high.
        
        WHAT THIS TESTS:
        Rating must be exactly 0 or 1, nothing else.
        
        EXPECTED RESULT:
        - is_valid = False
        - errors contains message with actual value received
        """
        data = {
            "user_id": "sarah",
            "movie_name": "Die Hard",
            "rating": 5  # Invalid! Should be 0 or 1
        }
        
        is_valid, errors = validator.validate_rating(data)
        
        assert is_valid == False, "Invalid rating should fail validation"
        assert any("rating must be 0 or 1" in error for error in errors)
        assert any("5" in error for error in errors), "Error should include actual value"
    
    def test_invalid_rating_negative(self, validator):
        """Test validation with negative rating value."""
        data = {
            "user_id": "sarah",
            "movie_name": "Die Hard",
            "rating": -1  # Invalid! Should be 0 or 1
        }
        
        is_valid, errors = validator.validate_rating(data)
        
        assert is_valid == False, "Negative rating should fail validation"
        assert any("rating must be 0 or 1" in error for error in errors)
    
    def test_wrong_type_rating(self, validator):
        """Test validation when rating is not an integer."""
        data = {
            "user_id": "sarah",
            "movie_name": "Die Hard",
            "rating": "1"  # String instead of int!
        }
        
        is_valid, errors = validator.validate_rating(data)
        
        assert is_valid == False, "Non-integer rating should fail validation"
        assert "rating must be an integer" in errors
    
    def test_valid_rating_zero(self, validator):
        """Test that rating of 0 (dislike) is valid."""
        data = {
            "user_id": "sarah",
            "movie_name": "Die Hard",
            "rating": 0  # Dislike - this is valid!
        }
        
        is_valid, errors = validator.validate_rating(data)
        
        assert is_valid == True, "Rating of 0 should be valid"
        assert errors == []
    
    def test_valid_rating_one(self, validator):
        """Test that rating of 1 (like) is valid."""
        data = {
            "user_id": "sarah",
            "movie_name": "Die Hard",
            "rating": 1  # Like - this is valid!
        }
        
        is_valid, errors = validator.validate_rating(data)
        
        assert is_valid == True, "Rating of 1 should be valid"
        assert errors == []
    
    def test_multiple_errors(self, validator):
        """
        Test validation when multiple fields have errors.
        
        WHAT THIS TESTS:
        Validation should catch ALL errors, not just the first one.
        
        EXPECTED RESULT:
        - is_valid = False
        - errors list contains multiple error messages
        """
        data = {
            "user_id": "",  # Empty!
            "movie_name": 123,  # Wrong type!
            "rating": 5  # Invalid value!
        }
        
        is_valid, errors = validator.validate_rating(data)
        
        assert is_valid == False, "Multiple errors should fail validation"
        assert len(errors) >= 3, "Should report all errors, not just one"
    
    # ========================================================================
    # BATCH VALIDATION TESTS
    # ========================================================================
    
    def test_batch_validation_all_valid(self, validator):
        """
        Test batch validation with all valid data.
        
        WHAT THIS TESTS:
        When all items in a batch are valid, they should all be in valid_data.
        
        EXPECTED RESULT:
        - valid_data contains all items
        - invalid_data is empty
        """
        ratings = [
            {"user_id": "sarah", "movie_name": "Die Hard", "rating": 1},
            {"user_id": "john", "movie_name": "The Matrix", "rating": 0},
            {"user_id": "bob", "movie_name": "Titanic", "rating": 1}
        ]
        
        valid_data, invalid_data = validator.validate_batch(ratings)
        
        assert len(valid_data) == 3, "All valid items should be in valid_data"
        assert len(invalid_data) == 0, "No invalid items should exist"
    
    def test_batch_validation_mixed(self, validator):
        """
        Test batch validation with mix of valid and invalid data.
        
        WHAT THIS TESTS:
        Batch validation should separate valid and invalid items correctly.
        
        EXPECTED RESULT:
        - valid_data contains only valid items
        - invalid_data contains only invalid items (with error messages attached)
        """
        ratings = [
            {"user_id": "sarah", "movie_name": "Die Hard", "rating": 1},  # Valid
            {"user_id": "", "movie_name": "The Matrix", "rating": 0},    # Invalid - empty user_id
            {"user_id": "bob", "movie_name": "Titanic", "rating": 5}     # Invalid - bad rating
        ]
        
        valid_data, invalid_data = validator.validate_batch(ratings)
        
        assert len(valid_data) == 1, "Should have 1 valid item"
        assert len(invalid_data) == 2, "Should have 2 invalid items"
        assert valid_data[0]["user_id"] == "sarah", "Valid item should be preserved"
        
        # Check that invalid items have error messages attached
        for invalid_item in invalid_data:
            assert "_validation_errors" in invalid_item, "Invalid items should have error messages"
            assert len(invalid_item["_validation_errors"]) > 0, "Error messages should not be empty"


# ============================================================================
# DATA PREPROCESSOR TESTS
# ============================================================================

class TestDataPreprocessor:
    """
    Test cases for DataPreprocessor class.
    
    WHAT THIS TESTS:
    - Data cleaning (whitespace removal)
    - Data normalization (title case, spacing)
    - Type conversion (string to int)
    - Error handling (invalid ratings)
    - Data safety (original not modified)
    """
    
    def test_preprocess_valid_data(self, preprocessor, valid_rating_data):
        """
        Test preprocessing with already clean data.
        
        WHAT THIS TESTS:
        Preprocessing should work even when data is already clean.
        
        EXPECTED RESULT:
        - Data remains the same (already clean)
        - Original data is not modified
        """
        original = valid_rating_data.copy()
        processed = preprocessor.preprocess_rating(valid_rating_data)
        
        # Check that original wasn't modified
        assert valid_rating_data == original, "Original data should not be modified"
        
        # Check processed data
        assert processed["user_id"] == "sarah"
        assert processed["movie_name"] == "Die Hard"
        assert processed["rating"] == 1
    
    def test_preprocess_whitespace_removal(self, preprocessor):
        """
        Test preprocessing removes whitespace from user_id and movie_name.
        
        WHAT THIS TESTS:
        Extra spaces at the start and end should be removed.
        
        EXPECTED RESULT:
        - "  sarah  " → "sarah"
        - "  Die Hard  " → "Die Hard"
        """
        data = {
            "user_id": "  sarah  ",
            "movie_name": "  Die Hard  ",
            "rating": 1
        }
        
        processed = preprocessor.preprocess_rating(data)
        
        assert processed["user_id"] == "sarah", "Whitespace should be removed from user_id"
        assert processed["movie_name"] == "Die Hard", "Whitespace should be removed from movie_name"
    
    def test_preprocess_movie_name_title_case(self, preprocessor):
        """
        Test preprocessing converts movie names to title case.
        
        WHAT THIS TESTS:
        Movie names should be normalized to title case (first letter of each word uppercase).
        
        EXPECTED RESULT:
        - "die hard" → "Die Hard"
        - "the matrix" → "The Matrix"
        """
        data = {
            "user_id": "sarah",
            "movie_name": "die hard",
            "rating": 1
        }
        
        processed = preprocessor.preprocess_rating(data)
        
        assert processed["movie_name"] == "Die Hard", "Movie name should be title case"
    
    def test_preprocess_movie_name_extra_spaces(self, preprocessor):
        """
        Test preprocessing removes extra spaces in the middle of movie names.
        
        WHAT THIS TESTS:
        Multiple spaces between words should become single spaces.
        
        EXPECTED RESULT:
        - "die  hard" → "Die Hard" (extra space removed)
        """
        data = {
            "user_id": "sarah",
            "movie_name": "die  hard",  # Two spaces!
            "rating": 1
        }
        
        processed = preprocessor.preprocess_rating(data)
        
        assert processed["movie_name"] == "Die Hard", "Extra spaces should be removed"
        assert "  " not in processed["movie_name"], "No double spaces should remain"
    
    def test_preprocess_string_rating_conversion(self, preprocessor):
        """
        Test preprocessing converts string ratings to integers.
        
        WHAT THIS TESTS:
        String ratings like "1" should be converted to integer 1.
        
        EXPECTED RESULT:
        - "1" → 1 (integer)
        - "0" → 0 (integer)
        """
        data = {
            "user_id": "sarah",
            "movie_name": "Die Hard",
            "rating": "1"  # String!
        }
        
        processed = preprocessor.preprocess_rating(data)
        
        assert isinstance(processed["rating"], int), "Rating should be converted to integer"
        assert processed["rating"] == 1, "String '1' should become integer 1"
    
    def test_preprocess_rating_zero_string(self, preprocessor):
        """Test preprocessing converts string "0" to integer 0."""
        data = {
            "user_id": "sarah",
            "movie_name": "Die Hard",
            "rating": "0"  # String zero
        }
        
        processed = preprocessor.preprocess_rating(data)
        
        assert isinstance(processed["rating"], int), "Rating should be integer"
        assert processed["rating"] == 0, "String '0' should become integer 0"
    
    def test_preprocess_invalid_rating_raises_error(self, preprocessor):
        """
        Test preprocessing raises error for invalid rating values.
        
        WHAT THIS TESTS:
        Invalid ratings (like 5 or "abc") should raise ValueError, not silently fail.
        
        EXPECTED RESULT:
        - ValueError is raised
        - Error message explains what went wrong
        """
        data = {
            "user_id": "sarah",
            "movie_name": "Die Hard",
            "rating": 5  # Invalid!
        }
        
        # Should raise ValueError
        with pytest.raises(ValueError) as exc_info:
            preprocessor.preprocess_rating(data)
        
        # Check error message
        assert "0 or 1" in str(exc_info.value), "Error should mention valid values"
        assert "5" in str(exc_info.value), "Error should include actual value"
    
    def test_preprocess_invalid_string_rating_raises_error(self, preprocessor):
        """Test preprocessing raises error for invalid string rating."""
        data = {
            "user_id": "sarah",
            "movie_name": "Die Hard",
            "rating": "abc"  # Can't convert to int!
        }
        
        with pytest.raises(ValueError):
            preprocessor.preprocess_rating(data)
    
    def test_preprocess_missing_fields(self, preprocessor):
        """
        Test preprocessing handles missing fields gracefully.
        
        WHAT THIS TESTS:
        Preprocessing should not crash if fields are missing (but should log warnings).
        
        EXPECTED RESULT:
        - No crash (handles missing fields)
        - Missing fields are not in processed data
        """
        data = {
            "user_id": "sarah"
            # Missing movie_name and rating!
        }
        
        processed = preprocessor.preprocess_rating(data)
        
        # Should not crash
        assert "user_id" in processed
        # Missing fields won't be in processed data
        assert "movie_name" not in processed or "movie_name" not in data
    
    def test_preprocess_original_data_not_modified(self, preprocessor):
        """
        Test that preprocessing doesn't modify original data.
        
        WHAT THIS TESTS:
        Preprocessing should create a copy, not modify the original dictionary.
        
        EXPECTED RESULT:
        - Original data unchanged
        - Processed data is a new dictionary
        """
        original = {
            "user_id": "  sarah  ",
            "movie_name": "die  hard",
            "rating": "1"
        }
        original_copy = original.copy()  # Keep a copy for comparison
        
        processed = preprocessor.preprocess_rating(original)
        
        # Original should be unchanged
        assert original == original_copy, "Original data should not be modified"
        assert original["user_id"] == "  sarah  ", "Original user_id should be unchanged"
        assert original["movie_name"] == "die  hard", "Original movie_name should be unchanged"
        
        # Processed should be different
        assert processed["user_id"] == "sarah", "Processed data should be cleaned"
        assert processed["movie_name"] == "Die Hard", "Processed data should be normalized"
    
    def test_normalize_rating_valid_integer(self, preprocessor):
        """
        Test normalize_rating method with valid integer.
        
        WHAT THIS TESTS:
        The normalize_rating method should accept valid integers (0 or 1).
        """
        assert preprocessor.normalize_rating(0) == 0
        assert preprocessor.normalize_rating(1) == 1
    
    def test_normalize_rating_valid_string(self, preprocessor):
        """Test normalize_rating method with valid string."""
        assert preprocessor.normalize_rating("0") == 0
        assert preprocessor.normalize_rating("1") == 1
    
    def test_normalize_rating_invalid_raises_error(self, preprocessor):
        """Test normalize_rating method raises error for invalid values."""
        with pytest.raises(ValueError):
            preprocessor.normalize_rating(5)
        
        with pytest.raises(ValueError):
            preprocessor.normalize_rating("abc")
        
        with pytest.raises(ValueError):
            preprocessor.normalize_rating(-1)
    
    # ========================================================================
    # BATCH PREPROCESSING TESTS
    # ========================================================================
    
    def test_batch_preprocessing_all_valid(self, preprocessor):
        """
        Test batch preprocessing with all valid data.
        
        WHAT THIS TESTS:
        When all items are valid, they should all be successfully processed.
        
        EXPECTED RESULT:
        - processed_data contains all items (cleaned)
        - failed_data is empty
        """
        ratings = [
            {"user_id": "  sarah  ", "movie_name": "die  hard", "rating": "1"},
            {"user_id": "john", "movie_name": "the matrix", "rating": 0}
        ]
        
        processed_data, failed_data = preprocessor.preprocess_batch(ratings)
        
        assert len(processed_data) == 2, "All items should be processed"
        assert len(failed_data) == 0, "No items should fail"
        assert processed_data[0]["movie_name"] == "Die Hard", "Should be normalized"
    
    def test_batch_preprocessing_mixed(self, preprocessor):
        """
        Test batch preprocessing with mix of valid and invalid data.
        
        WHAT THIS TESTS:
        Batch preprocessing should separate successful and failed items.
        
        EXPECTED RESULT:
        - processed_data contains successfully processed items
        - failed_data contains failed items (with error messages)
        """
        ratings = [
            {"user_id": "sarah", "movie_name": "Die Hard", "rating": 1},  # Valid
            {"user_id": "bob", "movie_name": "Titanic", "rating": 5}      # Invalid rating
        ]
        
        processed_data, failed_data = preprocessor.preprocess_batch(ratings)
        
        assert len(processed_data) == 1, "Should have 1 processed item"
        assert len(failed_data) == 1, "Should have 1 failed item"
        
        # Check failed item has error message
        assert "_preprocessing_error" in failed_data[0], "Failed items should have error messages"
        assert "0 or 1" in failed_data[0]["_preprocessing_error"], "Error should mention valid values"


# ============================================================================
# INTEGRATION TESTS (Testing Validation + Preprocessing Together)
# ============================================================================

class TestValidationAndPreprocessingIntegration:
    """
    Test cases that combine validation and preprocessing.
    
    WHAT THIS TESTS:
    - How validation and preprocessing work together
    - Real-world scenarios where both are used
    """
    
    def test_validate_then_preprocess_workflow(self, validator, preprocessor):
        """
        Test the typical workflow: validate first, then preprocess.
        
        WHAT THIS TESTS:
        This is how the code is used in the real application:
        1. Validate data (check if it's correct)
        2. If valid, preprocess it (clean it up)
        
        EXPECTED RESULT:
        - Validation passes
        - Preprocessing cleans the data
        """
        data = {
            "user_id": "  sarah  ",
            "movie_name": "die  hard",
            "rating": 1
        }
        
        # Step 1: Validate
        is_valid, errors = validator.validate_rating(data)
        assert is_valid == True, "Data should pass validation"
        
        # Step 2: Preprocess
        processed = preprocessor.preprocess_rating(data)
        assert processed["user_id"] == "sarah", "Should be cleaned"
        assert processed["movie_name"] == "Die Hard", "Should be normalized"
    
    def test_preprocess_then_validate_workflow(self, validator, preprocessor):
        """
        Test workflow: preprocess first, then validate.
        
        WHAT THIS TESTS:
        Sometimes we preprocess messy data first, then validate the cleaned version.
        
        EXPECTED RESULT:
        - Preprocessing cleans the data
        - Cleaned data passes validation
        """
        messy_data = {
            "user_id": "  sarah  ",
            "movie_name": "die  hard",
            "rating": "1"  # String!
        }
        
        # Step 1: Preprocess (clean it up)
        processed = preprocessor.preprocess_rating(messy_data)
        
        # Step 2: Validate the cleaned data
        is_valid, errors = validator.validate_rating(processed)
        assert is_valid == True, "Cleaned data should pass validation"
        assert processed["rating"] == 1, "Rating should be integer after preprocessing"


# ============================================================================
# RUN TESTS
# ============================================================================

if __name__ == "__main__":
    """
    Run tests directly with Python (alternative to pytest).
    
    This allows running: python test_data_quality.py
    """
    pytest.main([__file__, "-v"])

