# Screenshot Instructions

## How to Add Screenshots to Your PowerPoint

You have shared two screenshots that should be included in your presentation. Here's how to add them:

### Screenshot 1: Login Page / Dashboard View
**File name**: `screenshot_1_login_page.png` (or any name you prefer)

**What it shows**:
- User Management System dashboard
- Login section (if visible) or Dashboard with "Welcome, user1!"
- Register New User form with empty fields
- Approval Requests section showing REQ001 and REQ002 as PENDING

**Where to use in PPT**:
- **Slide 5**: Sample Web Application - Show the actual UI
- **Slide 14**: Results & Metrics - Show the application in action

### Screenshot 2: Successful Operations
**File name**: `screenshot_2_operations.png` (or any name you prefer)

**What it shows**:
- Dashboard after successful operations
- Success message: "User Hitesh1 registered successfully!"
- Approval Requests showing REQ001 and REQ002 as APPROVED (green)
- Success message: "Request REQ002 approved successfully!"

**Where to use in PPT**:
- **Slide 14**: Results & Metrics - Show successful test execution
- **Slide 17**: Test Execution Results - Demonstrate actual results
- **Slide 19**: Conclusion - Show working system

## Steps to Add Screenshots:

1. **Save the screenshots** you shared to this `results/` folder
   - Name them descriptively (e.g., `screenshot_login.png`, `screenshot_success.png`)

2. **Insert into PowerPoint**:
   - Open your PowerPoint presentation
   - Navigate to the relevant slide
   - Insert → Pictures → This Device
   - Select your screenshot
   - Resize and position as needed

3. **Best Practices**:
   - Keep screenshots clear and readable
   - Add captions if needed: "Figure: User Management System Dashboard"
   - Consider adding borders or shadows for better visibility
   - Ensure screenshots are large enough to see details

## Alternative: Direct Screenshot Capture

If you want to take fresh screenshots:

1. Start your web application:
   ```bash
   python -m http.server 8000 --directory app
   ```

2. Open in browser: `http://localhost:8000`

3. Take screenshots:
   - Press `Windows + Shift + S` (Windows Snipping Tool)
   - Or use any screenshot tool
   - Save to `results/` folder

4. Insert into PowerPoint as described above

## Presentation Tips

- **Slide 5 (Sample Web Application)**: Use Screenshot 1 to show the interface
- **Slide 14 (Results & Metrics)**: Use Screenshot 2 to show successful operations
- **Slide 17 (Test Execution Results)**: Combine both screenshots or use Screenshot 2
- **Conclusion Slide**: Use Screenshot 2 to end on a positive note showing working system

---

**Note**: Make sure screenshots are saved in this `results/` folder and referenced properly in your presentation.

