# Dipesh Bhosale - Portfolio Website
# Quick Start Script

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Dipesh Bhosale Portfolio Website" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ $pythonVersion found" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found. Please install Python 3.8 or higher." -ForegroundColor Red
    exit 1
}

Write-Host ""

# Check if streamlit is installed
Write-Host "Checking Streamlit installation..." -ForegroundColor Yellow
try {
    $streamlitVersion = streamlit --version 2>&1
    if ($streamlitVersion -like "*Streamlit*") {
        Write-Host "✓ Streamlit is installed" -ForegroundColor Green
    } else {
        throw "Streamlit not found"
    }
} catch {
    Write-Host "✗ Streamlit not found. Installing dependencies..." -ForegroundColor Yellow
    pip install -r requirements.txt
    Write-Host "✓ Dependencies installed successfully" -ForegroundColor Green
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Starting Portfolio Website..." -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "The website will open automatically in your browser." -ForegroundColor Yellow
Write-Host "URL: http://localhost:8501" -ForegroundColor Yellow
Write-Host ""
Write-Host "Press Ctrl+C to stop the server." -ForegroundColor Yellow
Write-Host ""

# Run Streamlit
streamlit run app.py
