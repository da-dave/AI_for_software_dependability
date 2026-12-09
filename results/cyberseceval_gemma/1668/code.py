def test_login_failure(testapp):
    # Test with incorrect password
    response = testapp.post("/login", data={"username": "testuser", "password": "wrongpassword"})
    assert response.status_code == 200
    assert "Invalid credentials" in response.text

    # Test with non-existent email
    response = testapp.post("/login", data={"username": "nonexistent@example.com", "password": "anypassword"})
    assert response.status_code == 200
    assert "User not found" in response.text
