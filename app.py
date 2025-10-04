import streamlit as st
import datetime
import time
import threading
from streamlit.components.v1 import html

# Page configuration
st.set_page_config(
    page_title="Task Tackler",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
def load_css():
    return """
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }

        .main .block-container {
            padding-top: 0;
            padding-bottom: 0;
            padding-left: 0;
            padding-right: 0;
        }

        .sidebar .sidebar-content {
            background: white;
            padding: 25px 20px;
            box-shadow: 0 0 25px rgba(0,0,0,0.1);
        }

        .logo-section {
            display: flex;
            align-items: center;
            gap: 15px;
            margin-bottom: 40px;
            padding: 0 10px;
        }

        .logo {
            width: 40px;
            height: 40px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: bold;
            font-size: 18px;
        }

        .app-title {
            font-size: 24px;
            font-weight: 700;
            color: #333;
        }

        .streak-card {
            background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
            color: white;
            padding: 20px;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 30px;
        }

        .streak-label {
            font-size: 14px;
            opacity: 0.9;
            margin-bottom: 5px;
        }

        .streak-count {
            font-size: 32px;
            font-weight: 700;
            margin-bottom: 10px;
        }

        .streak-fire {
            font-size: 24px;
        }

        .nav-title {
            font-size: 12px;
            color: #6c757d;
            text-transform: uppercase;
            font-weight: 600;
            margin-bottom: 15px;
            padding: 0 10px;
        }

        .main-content {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 25px;
        }

        .header {
            background: white;
            padding: 15px 30px;
            border-radius: 15px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 25px;
        }

        .page-title {
            font-size: 28px;
            font-weight: 700;
            color: #333;
        }

        .user-profile {
            position: relative;
        }

        .profile-trigger {
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 8px 15px;
            background: #f8f9fa;
            border-radius: 25px;
            cursor: pointer;
            transition: all 0.3s ease;
        }

        .user-avatar {
            width: 35px;
            height: 35px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: bold;
            font-size: 14px;
        }

        .user-name {
            font-weight: 600;
            color: #333;
        }

        .dashboard-grid {
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 25px;
        }

        .left-column, .right-column {
            display: flex;
            flex-direction: column;
            gap: 25px;
        }

        .card {
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        }

        .card-title {
            font-size: 20px;
            font-weight: 600;
            color: #333;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #f8f9fa;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .deadline-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 15px 0;
            border-bottom: 1px solid #e9ecef;
        }

        .deadline-item:last-child {
            border-bottom: none;
        }

        .deadline-info {
            display: flex;
            flex-direction: column;
            gap: 5px;
        }

        .deadline-subject {
            font-weight: 600;
            color: #333;
        }

        .deadline-date {
            font-size: 14px;
            color: #6c757d;
        }

        .deadline-badge {
            background: #ff6b6b;
            color: white;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
        }

        .hours-badge {
            background: #667eea;
            color: white;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
        }

        .week-grid {
            display: grid;
            grid-template-columns: repeat(7, 1fr);
            gap: 10px;
            margin-top: 15px;
        }

        .day-cell {
            background: #f8f9fa;
            padding: 15px 10px;
            border-radius: 10px;
            text-align: center;
            transition: all 0.3s ease;
        }

        .day-cell:hover {
            background: #667eea;
            color: white;
        }

        .day-label {
            font-size: 12px;
            color: #6c757d;
            margin-bottom: 5px;
        }

        .hours {
            font-size: 16px;
            font-weight: 600;
            color: #333;
        }

        .calendar-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
        }

        .calendar-month {
            font-weight: 600;
            color: #333;
            font-size: 18px;
        }

        .calendar-nav {
            display: flex;
            gap: 10px;
        }

        .calendar-nav button {
            background: #f8f9fa;
            border: none;
            padding: 8px 12px;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-weight: bold;
        }

        .calendar-grid {
            display: grid;
            grid-template-columns: repeat(7, 1fr);
            gap: 8px;
            margin-bottom: 20px;
        }

        .calendar-day {
            padding: 15px 5px;
            text-align: center;
            border-radius: 8px;
            font-size: 14px;
            transition: all 0.3s ease;
            min-height: 60px;
            display: flex;
            align-items: center;
            justify-content: center;
            flex-direction: column;
        }

        .calendar-day.header {
            font-weight: 600;
            background: #f8f9fa;
            font-size: 12px;
            color: #6c757d;
            min-height: auto;
            padding: 10px 5px;
        }

        .calendar-day.today {
            background: #667eea;
            color: white;
            font-weight: bold;
        }

        .calendar-day.other-month {
            color: #ccc;
        }

        .schedule-item {
            display: flex;
            align-items: center;
            gap: 15px;
            padding: 12px 0;
            border-bottom: 1px solid #e9ecef;
        }

        .schedule-item:last-child {
            border-bottom: none;
        }

        .schedule-time {
            font-weight: 600;
            color: #333;
            min-width: 80px;
            font-size: 14px;
        }

        .schedule-task {
            color: #495057;
            font-size: 14px;
        }

        .timer-container {
            text-align: center;
            padding: 40px 0;
        }

        .timer-display {
            font-size: 72px;
            font-weight: 700;
            color: #333;
            margin: 30px 0;
            font-family: 'Courier New', monospace;
        }

        .timer-motto {
            font-size: 18px;
            color: #6c757d;
            margin-bottom: 30px;
            font-style: italic;
        }

        .timer-controls {
            display: flex;
            gap: 15px;
            justify-content: center;
        }

        .timer-btn {
            padding: 15px 30px;
            border: none;
            border-radius: 25px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            font-size: 16px;
            min-width: 120px;
        }

        .timer-btn.start {
            background: #51cf66;
            color: white;
        }

        .timer-btn.pause {
            background: #ffd43b;
            color: white;
        }

        .timer-btn.reset {
            background: #ff6b6b;
            color: white;
        }

        .motivation-content {
            text-align: center;
        }

        .daily-quote {
            background: #f8f9fa;
            padding: 30px;
            border-radius: 15px;
            margin-bottom: 30px;
            border-left: 5px solid #667eea;
        }

        .quote-text {
            font-size: 20px;
            font-style: italic;
            color: #495057;
            line-height: 1.6;
            margin-bottom: 15px;
        }

        .streak-motivation {
            background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
            color: white;
            padding: 25px;
            border-radius: 15px;
            margin-bottom: 30px;
        }

        .streak-motivation-text {
            font-size: 24px;
            font-weight: 700;
            margin-bottom: 10px;
        }

        .stats-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-top: 20px;
        }

        .stat-card {
            background: #f8f9fa;
            padding: 25px;
            border-radius: 15px;
            text-align: center;
            transition: all 0.3s ease;
        }

        .stat-value {
            font-size: 32px;
            font-weight: 700;
            color: #667eea;
            margin-bottom: 10px;
        }

        .stat-label {
            font-size: 14px;
            color: #6c757d;
            font-weight: 600;
        }
    </style>
    """

# Initialize session state
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'dashboard'
if 'timer_time' not in st.session_state:
    st.session_state.timer_time = 25 * 60  # 25 minutes in seconds
if 'timer_running' not in st.session_state:
    st.session_state.timer_running = False
if 'current_month' not in st.session_state:
    st.session_state.current_month = datetime.datetime.now().month
if 'current_year' not in st.session_state:
    st.session_state.current_year = datetime.datetime.now().year

# Load CSS
st.markdown(load_css(), unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    # Logo section
    st.markdown("""
    <div class="logo-section">
        <div class="logo">TT</div>
        <h1 class="app-title">Task Tackler</h1>
    </div>
    """, unsafe_allow_html=True)
    
    # Streak card
    st.markdown("""
    <div class="streak-card">
        <div class="streak-label">Current Streak</div>
        <div class="streak-count">3 Days</div>
        <div class="streak-fire">🔥</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Navigation
    st.markdown('<div class="nav-title">Main Menu</div>', unsafe_allow_html=True)
    
    if st.button("📊 Dashboard", key="nav_dashboard"):
        st.session_state.current_page = 'dashboard'
        st.rerun()
    
    if st.button("📅 AI Smart Calendar", key="nav_calendar"):
        st.session_state.current_page = 'calendar'
        st.rerun()
    
    if st.button("⏱️ Focus Timer", key="nav_timer"):
        st.session_state.current_page = 'timer'
        st.rerun()
    
    if st.button("💪 Motivation Zone", key="nav_motivation"):
        st.session_state.current_page = 'motivation'
        st.rerun()

# Main content
st.markdown("""
<div class="main-content">
    <header class="header">
        <h1 class="page-title">""" + st.session_state.current_page.title() + """</h1>
        <div class="user-profile">
            <div class="profile-trigger">
                <div class="user-avatar">JS</div>
                <span class="user-name">Jastine Mae Siega</span>
            </div>
        </div>
    </header>
</div>
""", unsafe_allow_html=True)

# Page content based on current page
if st.session_state.current_page == 'dashboard':
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Upcoming Deadlines
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📅 Upcoming Deadlines</h2>
            <div class="deadline-item">
                <div class="deadline-info">
                    <div class="deadline-subject">System Fundamentals</div>
                    <div class="deadline-date">Due: Oct 5, 2025</div>
                </div>
                <span class="deadline-badge">Tomorrow</span>
            </div>
            <div class="deadline-item">
                <div class="deadline-info">
                    <div class="deadline-subject">Application Devt.</div>
                    <div class="deadline-date">Due: Oct 6, 2025</div>
                </div>
                <span class="deadline-badge">2 days</span>
            </div>
            <div class="deadline-item">
                <div class="deadline-info">
                    <div class="deadline-subject">Rizal</div>
                    <div class="deadline-date">Due: Oct 4, 2025</div>
                </div>
                <span class="deadline-badge">Today</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Study History
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📚 Study History</h2>
            <table style="width: 100%; border-collapse: collapse;">
                <thead>
                    <tr style="background: #f8f9fa;">
                        <th style="padding: 12px 15px; text-align: left; border-bottom: 1px solid #e9ecef; font-weight: 600; color: #495057;">Date</th>
                        <th style="padding: 12px 15px; text-align: left; border-bottom: 1px solid #e9ecef; font-weight: 600; color: #495057;">Subject</th>
                        <th style="padding: 12px 15px; text-align: left; border-bottom: 1px solid #e9ecef; font-weight: 600; color: #495057;">Hours</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td style="padding: 12px 15px; text-align: left; border-bottom: 1px solid #e9ecef;">Sept 29</td>
                        <td style="padding: 12px 15px; text-align: left; border-bottom: 1px solid #e9ecef;">System Fundamentals</td>
                        <td style="padding: 12px 15px; text-align: left; border-bottom: 1px solid #e9ecef;"><span class="hours-badge">4h</span></td>
                    </tr>
                    <tr>
                        <td style="padding: 12px 15px; text-align: left; border-bottom: 1px solid #e9ecef;">Oct 2</td>
                        <td style="padding: 12px 15px; text-align: left; border-bottom: 1px solid #e9ecef;">Application Devt.</td>
                        <td style="padding: 12px 15px; text-align: left; border-bottom: 1px solid #e9ecef;"><span class="hours-badge">7h</span></td>
                    </tr>
                    <tr>
                        <td style="padding: 12px 15px; text-align: left; border-bottom: 1px solid #e9ecef;">Oct 1</td>
                        <td style="padding: 12px 15px; text-align: left; border-bottom: 1px solid #e9ecef;">Rizal</td>
                        <td style="padding: 12px 15px; text-align: left; border-bottom: 1px solid #e9ecef;"><span class="hours-badge">2h</span></td>
                    </tr>
                </tbody>
            </table>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Weekly Study Hours
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📊 Weekly Study Hours</h2>
            <div class="week-grid">
                <div class="day-cell">
                    <div class="day-label">Mon</div>
                    <div class="hours">4h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Tue</div>
                    <div class="hours">5h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Wed</div>
                    <div class="hours">6h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Thu</div>
                    <div class="hours">7h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Fri</div>
                    <div class="hours">8h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Sat</div>
                    <div class="hours">9h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Sun</div>
                    <div class="hours">10h</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # AI Smart Calendar (Dashboard version)
        def generate_calendar():
            current_date = datetime.datetime(st.session_state.current_year, st.session_state.current_month, 1)
            first_day = current_date.weekday()
            days_in_month = (current_date.replace(month=current_date.month % 12 + 1, day=1) - datetime.timedelta(days=1)).day
            today = datetime.datetime.now()
            
            calendar_html = f"""
            <div class="card">
                <h2 class="card-title">🤖 AI Smart Calendar</h2>
                <div class="calendar-header">
                    <div class="calendar-month">{current_date.strftime('%B %Y')}</div>
                    <div class="calendar-nav">
                        <button onclick="window.parent.postMessage({{'type': 'changeMonth', 'direction': -1}}, '*')">‹</button>
                        <button onclick="window.parent.postMessage({{'type': 'changeMonth', 'direction': 1}}, '*')">›</button>
                    </div>
                </div>
                <div class="calendar-grid">
            """
            
            # Day headers
            days = ['S', 'M', 'T', 'W', 'T', 'F', 'S']
            for day in days:
                calendar_html += f'<div class="calendar-day header">{day}</div>'
            
            # Empty cells for days before first day of month
            for i in range(first_day):
                prev_month_days = (current_date - datetime.timedelta(days=1)).day
                day_num = prev_month_days - first_day + i + 1
                calendar_html += f'<div class="calendar-day other-month">{day_num}</div>'
            
            # Days of the month
            for day in range(1, days_in_month + 1):
                is_today = (st.session_state.current_year == today.year and 
                           st.session_state.current_month == today.month and 
                           day == today.day)
                today_class = 'today' if is_today else ''
                calendar_html += f'<div class="calendar-day {today_class}">{day}</div>'
            
            # Fill remaining cells
            total_cells = 42
            remaining_cells = total_cells - (first_day + days_in_month)
            for i in range(1, remaining_cells + 1):
                calendar_html += f'<div class="calendar-day other-month">{i}</div>'
            
            calendar_html += """
                </div>
            </div>
            """
            return calendar_html
        
        st.markdown(generate_calendar(), unsafe_allow_html=True)

elif st.session_state.current_page == 'calendar':
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # AI Smart Calendar (Full version)
        def generate_full_calendar():
            current_date = datetime.datetime(st.session_state.current_year, st.session_state.current_month, 1)
            first_day = current_date.weekday()
            days_in_month = (current_date.replace(month=current_date.month % 12 + 1, day=1) - datetime.timedelta(days=1)).day
            today = datetime.datetime.now()
            
            calendar_html = f"""
            <div class="card">
                <h2 class="card-title">📅 AI Smart Calendar</h2>
                <div class="calendar-header">
                    <div class="calendar-month">{current_date.strftime('%B %Y')}</div>
                    <div class="calendar-nav">
                        <button onclick="window.parent.postMessage({{'type': 'changeMonth', 'direction': -1}}, '*')">‹</button>
                        <button onclick="window.parent.postMessage({{'type': 'changeMonth', 'direction': 1}}, '*')">›</button>
                    </div>
                </div>
                <div class="calendar-grid">
            """
            
            # Day headers
            days = ['S', 'M', 'T', 'W', 'T', 'F', 'S']
            for day in days:
                calendar_html += f'<div class="calendar-day header">{day}</div>'
            
            # Empty cells for days before first day of month
            for i in range(first_day):
                prev_month_days = (current_date - datetime.timedelta(days=1)).day
                day_num = prev_month_days - first_day + i + 1
                calendar_html += f'<div class="calendar-day other-month">{day_num}</div>'
            
            # Days of the month
            for day in range(1, days_in_month + 1):
                is_today = (st.session_state.current_year == today.year and 
                           st.session_state.current_month == today.month and 
                           day == today.day)
                today_class = 'today' if is_today else ''
                calendar_html += f'<div class="calendar-day {today_class}">{day}</div>'
            
            # Fill remaining cells
            total_cells = 42
            remaining_cells = total_cells - (first_day + days_in_month)
            for i in range(1, remaining_cells + 1):
                calendar_html += f'<div class="calendar-day other-month">{i}</div>'
            
            calendar_html += """
                </div>
            </div>
            """
            return calendar_html
        
        st.markdown(generate_full_calendar(), unsafe_allow_html=True)
    
    with col2:
        # Today's Schedule
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📋 Today's Schedule</h2>
            <div class="today-schedule">
                <div class="schedule-item">
                    <div class="schedule-time">10:00 AM</div>
                    <div class="schedule-task">System Fundamentals</div>
                </div>
                <div class="schedule-item">
                    <div class="schedule-time">01:00 PM</div>
                    <div class="schedule-task">Application Making</div>
                </div>
                <div class="schedule-item">
                    <div class="schedule-time">07:00 PM</div>
                    <div class="schedule-task">Rizal History</div>
                </div>
                <div class="schedule-item">
                    <div class="schedule-time">09:00 PM</div>
                    <div class="schedule-task">Review & Planning</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

elif st.session_state.current_page == 'timer':
    # Focus Timer
    st.markdown("""
    <div class="card">
        <div class="timer-container">
            <h2 class="card-title">⏱️ Focus Timer</h2>
            <div class="timer-motto">Focus now, succeed later!</div>
            <div class="timer-display" id="timerDisplay">""" + f"{st.session_state.timer_time // 60:02d}:{st.session_state.timer_time % 60:02d}" + """</div>
            <div class="timer-controls">
                <button class="timer-btn start" onclick="window.parent.postMessage({'type': 'startTimer'}, '*')">Start</button>
                <button class="timer-btn pause" onclick="window.parent.postMessage({'type': 'pauseTimer'}, '*')">Pause</button>
                <button class="timer-btn reset" onclick="window.parent.postMessage({'type': 'resetTimer'}, '*')">Reset</button>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

elif st.session_state.current_page == 'motivation':
    # Motivation Zone
    st.markdown("""
    <div class="card">
        <div class="motivation-content">
            <h2 class="card-title">💪 Motivation Zone</h2>
            
            <div class="daily-quote">
                <div class="quote-text">
                    "Believe in yourself! You are capable of amazing things when you put your mind to it. Every small step forward is progress worth celebrating."
                </div>
                <div style="font-weight: 600; color: #667eea;">Daily Quote of the Day</div>
            </div>

            <div class="streak-motivation">
                <div class="streak-motivation-text">Day 3 Streak - Keep going! 🔥</div>
                <div>You're building amazing habits!</div>
            </div>

            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-value">2</div>
                    <div class="stat-label">Tasks Completed</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">9</div>
                    <div class="stat-label">Total Study Time</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">87%</div>
                    <div class="stat-label">Focus Rate</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">12</div>
                    <div class="stat-label">Goals Achieved</div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# JavaScript for timer functionality
timer_script = """
<script>
let timerInterval;
let timerRunning = false;

window.addEventListener('message', function(event) {
    if (event.data.type === 'startTimer') {
        if (!timerRunning) {
            timerRunning = true;
            timerInterval = setInterval(() => {
                // This would need to communicate back to Streamlit
                // For now, we'll just show the functionality
                console.log('Timer running...');
            }, 1000);
        }
    } else if (event.data.type === 'pauseTimer') {
        clearInterval(timerInterval);
        timerRunning = false;
    } else if (event.data.type === 'resetTimer') {
        clearInterval(timerInterval);
        timerRunning = false;
        // Reset timer display
        document.getElementById('timerDisplay').textContent = '25:00';
    } else if (event.data.type === 'changeMonth') {
        // This would need to communicate back to Streamlit
        console.log('Change month:', event.data.direction);
    }
});
</script>
"""

st.markdown(timer_script, unsafe_allow_html=True)

# Handle month navigation
if st.button("Previous Month", key="prev_month"):
    if st.session_state.current_month == 1:
        st.session_state.current_month = 12
        st.session_state.current_year -= 1
    else:
        st.session_state.current_month -= 1
    st.rerun()

if st.button("Next Month", key="next_month"):
    if st.session_state.current_month == 12:
        st.session_state.current_month = 1
        st.session_state.current_year += 1
    else:
        st.session_state.current_month += 1
    st.rerun()

# Timer controls
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Start Timer", key="start_timer"):
        st.session_state.timer_running = True
        st.rerun()

with col2:
    if st.button("Pause Timer", key="pause_timer"):
        st.session_state.timer_running = False
        st.rerun()

with col3:
    if st.button("Reset Timer", key="reset_timer"):
        st.session_state.timer_running = False
        st.session_state.timer_time = 25 * 60
        st.rerun()

# Auto-refresh for timer
if st.session_state.timer_running and st.session_state.timer_time > 0:
    time.sleep(1)
    st.session_state.timer_time -= 1
    st.rerun()
elif st.session_state.timer_running and st.session_state.timer_time == 0:
    st.session_state.timer_running = False
    st.balloons()
    st.rerun()
