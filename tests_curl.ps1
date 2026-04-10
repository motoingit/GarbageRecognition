# tests_curl.ps1
# Automated tests for verifying backend functionality

Write-Host "Testing backend /api/status"
$status = Invoke-RestMethod -Uri "http://localhost:8000/api/status" -Method Get
Write-Host "Status Response:"
$status | Format-List

Write-Host "`nTesting backend /api/events Creation (Simulated garbage detection)"
$body = @{
    event_type = "garbage"
    location = @{
        lat = 37.7749
        lng = -122.4194
    }
    confidence = 0.89
    image_url = "http://localhost:8000/images/test.jpg"
    classes_detected = @("plastic", "bottle")
} | ConvertTo-Json

$post_response = Invoke-RestMethod -Uri "http://localhost:8000/api/events" -Method Post -Body $body -ContentType "application/json"
Write-Host "Post Response:"
$post_response | Format-List

Write-Host "`nTesting backend /api/events Fetch Retrieval"
$get_response = Invoke-RestMethod -Uri "http://localhost:8000/api/events?limit=5" -Method Get
Write-Host "Get Events Output:"
$get_response | Format-List
Write-Host "Testing Complete."
