"""
Generates synthetic TechCorp company documents and writes them to data/documents/.
Run this script once before starting the server:
    python -m data.synthetic_data
"""

import os

DOCUMENTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "documents")


DOCUMENTS = {
    # ------------------------------------------------------------------ 1
    "leave_policy.txt": """
TECHCORP — LEAVE POLICY (Effective January 1, 2026)
=====================================================

1. CASUAL LEAVE (CL)
   • Entitlement: 12 days per calendar year.
   • Maximum 3 consecutive days at a time.
   • Cannot be carried forward to the next year.
   • Must be applied at least 1 day in advance (except emergencies).

2. SICK LEAVE (SL)
   • Entitlement: 10 days per calendar year.
   • A medical certificate is required for absences of 3 or more consecutive days.
   • Unused sick leave may be carried forward up to a maximum accumulation of 30 days.

3. EARNED / PRIVILEGE LEAVE (EL)
   • Entitlement: 15 days per calendar year.
   • Earned at the rate of 1.25 days per month of service.
   • Must be applied at least 7 days in advance.
   • Can be carried forward up to a maximum of 45 days.
   • Encashment of unused EL is allowed at the time of separation.

4. MATERNITY LEAVE
   • Female employees: 26 weeks of paid leave for the first two children;
     12 weeks for the third child onwards.
   • Applicable after 80 days of continuous service.

5. PATERNITY LEAVE
   • Male employees: 10 working days of paid leave.
   • Must be availed within 3 months of the child's birth.

6. COMPENSATORY OFF
   • Granted when an employee works on a gazetted holiday or weekend
     at management's request.
   • Must be availed within 30 days of accrual.

7. LOSS OF PAY (LOP)
   • Any absence beyond entitled leave is treated as Loss of Pay.
   • Prolonged LOP (>5 days) requires HR and manager approval.

8. LEAVE APPLICATION PROCESS
   • All leave requests must be submitted through the TechCorp HR Portal.
   • Approvals require manager sign-off within 2 business days.
   • Emergency leave must be regularised within 3 days of resuming work.

Contact: hr-leave@techcorp.com | Ext: 2200
""".strip(),

    # ------------------------------------------------------------------ 2
    "work_from_home_policy.txt": """
TECHCORP — WORK FROM HOME (WFH) POLICY
========================================

1. ELIGIBILITY
   • All confirmed employees who have completed 6 months of service.
   • Interns and probationary employees require manager approval.

2. WFH ALLOWANCE
   • Up to 8 WFH days per month for eligible employees.
   • Departments may set specific in-office days (e.g., Tuesdays and Thursdays).

3. CORE HOURS
   • Employees must be available online between 10:00 AM and 4:00 PM IST
     regardless of their WFH location.
   • Flexible hours outside the core window.

4. EQUIPMENT & CONNECTIVITY
   • TechCorp provides a one-time WFH setup allowance of INR 15,000.
   • Employees must maintain a stable internet connection (minimum 50 Mbps).
   • Company-issued laptops must be used; personal devices are not permitted
     for accessing production systems.

5. SECURITY
   • VPN must be active at all times while accessing company resources.
   • Screen-lock policy: auto-lock after 5 minutes of inactivity.
   • Confidential meetings should be taken in a private setting.

6. REPORTING & ACCOUNTABILITY
   • Daily stand-up attendance is mandatory.
   • End-of-day summary email to the reporting manager.

7. REVOCATION
   • WFH privileges may be revoked if productivity benchmarks are not met
     for two consecutive review cycles.

Contact: it-support@techcorp.com | Ext: 3100
""".strip(),

    # ------------------------------------------------------------------ 3
    "code_of_conduct.txt": """
TECHCORP — CODE OF CONDUCT & ETHICS
=====================================

1. INTEGRITY & HONESTY
   • Employees must conduct business with the highest ethical standards.
   • Falsification of records, reports, or expense claims is grounds for
     immediate termination.

2. ANTI-HARASSMENT
   • TechCorp has zero tolerance for harassment of any kind — sexual,
     verbal, physical, or psychological.
   • Complaints can be filed with the Internal Complaints Committee (ICC)
     via ethics@techcorp.com.

3. CONFLICT OF INTEREST
   • Employees must disclose any personal or financial interests that may
     conflict with company interests.
   • Moonlighting or freelance work in the same industry requires prior
     written approval from the VP of the department.

4. CONFIDENTIALITY
   • All proprietary information, trade secrets, and client data must remain
     confidential during and after employment.
   • NDAs are binding for 2 years post-separation.

5. GIFTS & ENTERTAINMENT
   • Employees may accept gifts valued at less than INR 3,000.
   • Any gift exceeding this value must be reported to the compliance team.

6. USE OF COMPANY RESOURCES
   • Company assets (laptops, software, vehicles) must be used solely for
     business purposes.
   • Limited personal use of email/internet is permitted.

7. SOCIAL MEDIA
   • Employees must not post confidential or defamatory content about
     TechCorp on social media.
   • Official TechCorp communications on social media are handled only by
     the Corporate Communications team.

8. REPORTING VIOLATIONS
   • Whistleblower hotline: 1800-TECHCORP (toll-free, anonymous).
   • No retaliation against employees who report violations in good faith.

Contact: ethics@techcorp.com | Ext: 1100
""".strip(),

    # ------------------------------------------------------------------ 4
    "it_security_policy.txt": """
TECHCORP — IT & INFORMATION SECURITY POLICY
=============================================

1. PASSWORD POLICY
   • Minimum 12 characters with upper, lower, digit, and special character.
   • Passwords must be changed every 90 days.
   • Multi-Factor Authentication (MFA) is mandatory for all systems.

2. DEVICE MANAGEMENT
   • All company-issued devices are enrolled in the Mobile Device Management
     (MDM) system.
   • Lost or stolen devices must be reported to IT within 1 hour.
   • Remote wipe will be initiated immediately upon report.

3. DATA CLASSIFICATION
   • Public, Internal, Confidential, and Restricted.
   • Restricted data (PII, financials) must be encrypted at rest and in transit.

4. ACCESS CONTROL
   • Role-Based Access Control (RBAC) is enforced across all systems.
   • Access reviews are conducted quarterly.
   • Terminated employees' access is revoked within 4 hours.

5. SOFTWARE INSTALLATION
   • Only IT-approved software may be installed on company devices.
   • Requests go through the IT Service Desk (servicedesk@techcorp.com).

6. INCIDENT RESPONSE
   • Security incidents must be reported to security@techcorp.com immediately.
   • The Security Operations Center (SOC) operates 24/7.
   • Mean Time to Respond (MTTR) target: 30 minutes for critical incidents.

7. ACCEPTABLE USE
   • Streaming services, torrenting, and non-work gaming are prohibited
     on the company network.
   • VPN split-tunnelling is disabled on all company devices.

Contact: security@techcorp.com | Ext: 4000
""".strip(),

    # ------------------------------------------------------------------ 5
    "compensation_benefits.txt": """
TECHCORP — COMPENSATION & BENEFITS OVERVIEW
=============================================

1. SALARY STRUCTURE
   • CTC Components: Basic Pay (40%), HRA (20%), Special Allowance (25%),
     PF Employer Contribution (12%), Gratuity (4.81%).
   • Salaries are credited on the last working day of each month.

2. ANNUAL INCREMENT
   • Performance-based increments are effective April 1 each year.
   • Average increment range: 8–15% based on rating.
   • Top performers (rating 5/5) may receive up to 25%.

3. BONUSES
   • Annual performance bonus: 10–20% of CTC, paid in June.
   • Spot bonuses of up to INR 50,000 for exceptional contributions.
   • Referral bonus: INR 30,000 for successful employee referrals.

4. HEALTH INSURANCE
   • Group Mediclaim: INR 5,00,000 coverage for employee + spouse + 2 children.
   • Top-up option available up to INR 25,00,000 at subsidised rates.
   • Dental and vision coverage included in the base plan.
   • OPD reimbursement: INR 15,000 per year.

5. RETIREMENT BENEFITS
   • Employee Provident Fund (EPF): 12% employer + 12% employee contribution.
   • Gratuity: payable after 5 years of continuous service as per the Payment
     of Gratuity Act.

6. OTHER PERKS
   • Meal vouchers: INR 2,200 per month (tax-free under INR 50/meal).
   • LTA (Leave Travel Allowance): INR 30,000 per year.
   • Mobile reimbursement: INR 1,500 per month.
   • Gym membership subsidy: 50% up to INR 12,000 per year.
   • Learning & Development budget: INR 50,000 per year per employee.

Contact: payroll@techcorp.com | Ext: 2300
""".strip(),

    # ------------------------------------------------------------------ 6
    "performance_review.txt": """
TECHCORP — PERFORMANCE REVIEW PROCESS
=======================================

1. REVIEW CYCLE
   • Annual review period: April 1 to March 31.
   • Mid-year checkpoint: October (informal, no rating).
   • Final review and rating: April.

2. RATING SCALE
   • 5 — Exceptional: Consistently exceeds all expectations.
   • 4 — Exceeds Expectations: Frequently goes above and beyond.
   • 3 — Meets Expectations: Delivers solid, reliable performance.
   • 2 — Needs Improvement: Falls short in some areas.
   • 1 — Unsatisfactory: Significant gaps; PIP recommended.

3. GOAL SETTING
   • Employees set 4–6 SMART goals at the start of each review cycle.
   • Goals are agreed upon with the reporting manager.
   • At least 1 goal must be a development/learning goal.

4. 360-DEGREE FEEDBACK
   • Feedback is collected from peers, direct reports, and cross-functional
     stakeholders.
   • Self-assessment is mandatory before the manager review.

5. CALIBRATION
   • Department-level calibration meetings ensure rating consistency.
   • Forced distribution: no more than 15% of employees may receive a
     rating of 5.

6. PERFORMANCE IMPROVEMENT PLAN (PIP)
   • Initiated for employees with a rating of 1 or consecutive rating of 2.
   • PIP duration: 90 days with bi-weekly check-ins.
   • Failure to improve may lead to role change or separation.

7. PROMOTION CRITERIA
   • Minimum 2 consecutive ratings of 4 or above.
   • Completion of a leadership development module (for managerial roles).
   • Recommendation by skip-level manager.

Contact: hr-performance@techcorp.com | Ext: 2400
""".strip(),

    # ------------------------------------------------------------------ 7
    "onboarding_guide.txt": """
TECHCORP — NEW EMPLOYEE ONBOARDING GUIDE
==========================================

WELCOME TO TECHCORP! Here is your onboarding checklist:

WEEK 1 — ORIENTATION
   • Day 1: Welcome session with HR (10:00 AM, Conference Room A).
   • Day 1: Collect employee ID badge, laptop, and access cards from IT.
   • Day 1: Complete mandatory compliance training (2 hours, online).
   • Day 2: Meet your buddy — an assigned peer for your first 90 days.
   • Day 2–3: Department orientation and introduction to team members.
   • Day 4–5: Review team documentation and set up development environment.

WEEK 2–4 — RAMP-UP
   • Complete role-specific training modules on TechCorp Learning Hub.
   • Shadow a senior team member for at least 3 working days.
   • Set initial 90-day goals with your manager.
   • Attend the "TechCorp Culture & Values" workshop.

MONTH 2–3 — INTEGRATION
   • Begin contributing to live projects under supervision.
   • First 1-on-1 with skip-level manager.
   • Complete mandatory security awareness training.
   • Submit 90-day self-assessment.

KEY CONTACTS
   • HR Onboarding: onboarding@techcorp.com | Ext: 2100
   • IT Help Desk: helpdesk@techcorp.com | Ext: 3000
   • Facilities: facilities@techcorp.com | Ext: 5000

OFFICE TIMINGS
   • General: 9:00 AM – 6:00 PM, Monday to Friday.
   • Flexible timing: Employees may start between 8:00 AM and 10:30 AM
     with manager approval.
   • Office locations: Bangalore (HQ), Hyderabad, Pune, Gurgaon.
""".strip(),

    # ------------------------------------------------------------------ 8
    "holiday_calendar_2026.txt": """
TECHCORP — HOLIDAY CALENDAR 2026
==================================

The following are company-observed paid holidays for the calendar year 2026.
All offices across India will remain closed on these dates.

  DATE              DAY         HOLIDAY
  ─────────────────────────────────────────
  Jan 1, 2026       Thursday    New Year's Day
  Jan 26, 2026      Monday      Republic Day
  Mar 10, 2026      Tuesday     Holi
  Mar 30, 2026      Monday      Id-ul-Fitr *
  Apr 2, 2026       Thursday    Ram Navami
  Apr 14, 2026      Tuesday     Dr. Ambedkar Jayanti
  May 1, 2026       Friday      May Day
  Jun 6, 2026       Saturday    Id-ul-Adha *
  Aug 15, 2026      Saturday    Independence Day
  Aug 22, 2026      Saturday    Janmashtami
  Oct 2, 2026       Friday      Gandhi Jayanti
  Oct 20, 2026      Tuesday     Dussehra
  Nov 9, 2026       Monday      Diwali
  Nov 10, 2026      Tuesday     Diwali (Day 2)
  Nov 30, 2026      Monday      Guru Nanak Jayanti
  Dec 25, 2026      Friday      Christmas

  * Dates are tentative and subject to moon sighting.

RESTRICTED HOLIDAYS (Choose any 2):
  Pongal, Baisakhi, Onam, Eid-e-Milad, Buddha Purnima, Mahavir Jayanti,
  Good Friday, Easter Monday, Ganesh Chaturthi, Navratri.

TOTAL PAID HOLIDAYS: 16 (fixed) + 2 (restricted) = 18

Note: If a holiday falls on a weekend, no compensatory off is provided
unless notified by HR.

Contact: hr-admin@techcorp.com | Ext: 2000
""".strip(),

    # ------------------------------------------------------------------ 9
    "expense_reimbursement.txt": """
TECHCORP — EXPENSE REIMBURSEMENT POLICY
=========================================

1. ELIGIBLE EXPENSES
   • Business travel (flights, trains, taxis, hotels).
   • Client entertainment and meals during business travel.
   • Conference and training registration fees.
   • Office supplies purchased for business use.

2. CLAIM LIMITS (per day, domestic travel)
   • Metro cities (Bangalore, Mumbai, Delhi, Hyderabad, Chennai, Pune, Kolkata):
     - Hotel: up to INR 6,000/night.
     - Meals: up to INR 1,500/day.
     - Local transport: up to INR 1,000/day.
   • Non-metro cities:
     - Hotel: up to INR 4,000/night.
     - Meals: up to INR 1,000/day.
     - Local transport: up to INR 700/day.

3. INTERNATIONAL TRAVEL
   • Per-diem rates as per the destination country (refer to HR portal).
   • Economy class for flights under 6 hours; premium economy for longer.
   • Business class requires VP-level approval.

4. SUBMISSION PROCESS
   • All claims must be submitted within 15 days of incurring the expense.
   • Original receipts or digital copies must be attached.
   • Claims are submitted via the TechCorp Expense Portal.

5. APPROVAL WORKFLOW
   • Claims up to INR 10,000: Manager approval.
   • Claims INR 10,001 – 50,000: Manager + Finance approval.
   • Claims above INR 50,000: VP + Finance approval.

6. REIMBURSEMENT TIMELINE
   • Approved claims are reimbursed within 10 business days.
   • Reimbursements are credited to the salary account.

7. NON-REIMBURSABLE EXPENSES
   • Personal phone calls, mini-bar charges, laundry (trips < 3 days),
     traffic fines, and tips exceeding 15%.

Contact: finance-expense@techcorp.com | Ext: 6000
""".strip(),

    # ------------------------------------------------------------------ 10
    "employee_handbook_faq.txt": """
TECHCORP — EMPLOYEE HANDBOOK & FAQ
====================================

COMPANY OVERVIEW
   • Founded: 2010 in Bangalore, India.
   • Industry: Enterprise Software & AI Solutions.
   • Employees: ~3,500 across 4 offices in India
     (Bangalore HQ, Hyderabad, Pune, Gurgaon).
   • CEO: Arjun Mehta.
   • CTO: Priya Sharma.
   • Mission: "Empowering businesses through intelligent technology."

FREQUENTLY ASKED QUESTIONS

Q: What are the office timings?
A: General office hours are 9:00 AM to 6:00 PM, Monday through Friday.
   Flexible start times between 8:00 AM and 10:30 AM are available with
   manager approval.

Q: How do I apply for leave?
A: Log in to the TechCorp HR Portal → My Leave → Apply Leave.
   Select the leave type, dates, and submit for manager approval.

Q: What is the dress code?
A: TechCorp follows a smart-casual dress code. Formal attire is expected
   for client-facing meetings. Fridays are casual dress days.

Q: How do I access the VPN?
A: Download GlobalProtect VPN from the IT portal. Use your AD credentials
   and MFA token to connect. Contact IT Help Desk (Ext: 3000) for issues.

Q: Can I work from a co-working space?
A: Yes, provided you maintain VPN connectivity and comply with the
   security policy. Inform your manager in advance.

Q: How do I request new software?
A: Submit a request via the IT Service Desk portal (servicedesk@techcorp.com).
   Approval typically takes 2–3 business days.

Q: What is the notice period?
A: The standard notice period is 60 days for all confirmed employees.
   Early release is at management's discretion and may involve
   notice-period buyout.

Q: How does the referral program work?
A: Refer candidates through the TechCorp Careers portal. If the referred
   candidate is hired and completes 90 days, you receive INR 30,000.

Q: Who do I contact for facilities issues?
A: Email facilities@techcorp.com or call Ext: 5000 for issues related to
   workspace, parking, cafeteria, and building access.

Q: How do I update my personal details (address, bank account, etc.)?
A: Go to TechCorp HR Portal → My Profile → Edit Details. Changes to bank
   accounts require verification and take 5 business days to process.

Contact: hr-general@techcorp.com | Ext: 2000
""".strip(),
}


def generate_documents():
    """Write all synthetic documents to the data/documents/ directory."""
    os.makedirs(DOCUMENTS_DIR, exist_ok=True)

    for filename, content in DOCUMENTS.items():
        filepath = os.path.join(DOCUMENTS_DIR, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"  ✔ Created: {filepath}")

    print(f"\n✅ Generated {len(DOCUMENTS)} documents in {DOCUMENTS_DIR}")


if __name__ == "__main__":
    generate_documents()
