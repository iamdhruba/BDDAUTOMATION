@echo off
echo Running tests with Allure...
cd /d "%~dp0"
myenv\Scripts\behave.exe Features -f allure_behave.formatter:AllureFormatter -o allure-results

echo.
echo Allure results generated in allure-results folder
echo.
echo To view the report:
echo 1. Install Allure commandline: npm install -g allure-commandline
echo 2. Generate report: allure generate allure-results -o allure-report --clean
echo 3. Open report: allure open allure-report
echo.
pause