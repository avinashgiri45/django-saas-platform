# Complete Testing Guide for Django SaaS Project

## Prerequisites

**Ensure server is running:**
```bash
python manage.py runserver
```

Access at: `http://127.0.0.1:8000/`

---

## Phase 1: Setup & Initial Configuration

### Step 1.1: Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```

**Follow prompts:**
- Username: `admin`
- Email: `admin@example.com`
- Password: (enter your password)

### Step 1.2: Create Test Tenant
```bash
python manage.py setup_tenant --tenant-name "Acme Corp" --domain "acme.local"
```

**Expected output:**
```
✓ Created tenant: Acme Corp
```

### Step 1.3: Create Groups & Permissions
```bash
python manage.py create_groups_permissions
```

**Expected output:**
```
Groups created successfully
Permissions assigned successfully
```

### Step 1.4: Verify Subscription Plans
```bash
python manage.py create_plans
```

**Expected output:**
```
✓ Created plan: Starter
✓ Created plan: Professional
✓ Created plan: Enterprise
```

---

## Phase 2: Authentication Testing

### Test 2.1: User Registration

1. **Navigate to:** `http://127.0.0.1:8000/register/`
2. **Fill in form:**
   - Username: `testuser`
   - Email: `testuser@example.com`
   - Password: `TestPass123!`
   - Confirm Password: `TestPass123!`
3. **Click:** "Register"

**Expected Result:**
- ✅ User account created
- ✅ Automatically logged in
- ✅ Redirected to home page
- ✅ Navbar shows "Logout (testuser)"

### Test 2.2: Logout

1. **Click:** "Logout" in navbar
2. **Expected Result:**
   - ✅ Logged out
   - ✅ Redirected to login page
   - ✅ Navbar shows "Login" and "Register" links

### Test 2.3: Login

1. **Navigate to:** `http://127.0.0.1:8000/login/`
2. **Enter credentials:**
   - Username: `testuser`
   - Password: `TestPass123!`
3. **Click:** "Login"

**Expected Result:**
   - ✅ Logged in successfully
   - ✅ Redirected to home page
   - ✅ Navbar shows "Logout (testuser)"

---

## Phase 3: Tenant & User Assignment

### Test 3.1: Assign User to Tenant (via Admin)

1. **Navigate to:** `http://127.0.0.1:8000/admin/`
2. **Login** with superuser credentials (admin)
3. **Click:** "Users" in the Core section
4. **Find and click:** `testuser`
5. **Set Tenant:** Select "Acme Corp" from dropdown
6. **Set Role:** Select "user" (default)
7. **Click:** "SAVE"

**Expected Result:**
   - ✅ User saved
   - ✅ User now associated with tenant

### Test 3.2: Verify Tenant Assignment

1. **Logout** from admin (if needed)
2. **Login** as `testuser`
3. **Navigate to:** `http://127.0.0.1:8000/projects/`

**Expected Result:**
   - ✅ Page loads successfully
   - ✅ Shows "No projects found." (or any existing projects)

---

## Phase 4: Project Management Testing

### Test 4.1: View Project List

1. **Login** as `testuser`
2. **Click:** "Projects" in navbar
3. **Navigate to:** `http://127.0.0.1:8000/projects/`

**Expected Result:**
   - ✅ Page displays
   - ✅ Shows "No projects found."

### Test 4.2: Create Project (via Admin)

1. **Navigate to:** `http://127.0.0.1:8000/admin/`
2. **Login** as superuser if needed
3. **Click:** "Projects" in Core section
4. **Click:** "ADD PROJECT" button
5. **Fill in:**
   - Name: `My First Project`
   - Tenant: `Acme Corp`
   - Description: `Testing the project management`
6. **Click:** "SAVE"

**Expected Result:**
   - ✅ Project created
   - ✅ Project list shows the new project

### Test 4.3: View Created Project

1. **Login** as `testuser`
2. **Navigate to:** `http://127.0.0.1:8000/projects/`

**Expected Result:**
   - ✅ "My First Project" appears in the list
   - ✅ Description is visible
   - ✅ Created date is shown

---

## Phase 5: Billing & Stripe Testing

### Test 5.1: Access Billing Page

1. **Login** as `testuser` (with tenant assigned)
2. **Navigate to:** `http://127.0.0.1:8000/billing/`

**Expected Result:**
   - ✅ Page loads successfully
   - ✅ Shows message: "No active subscription. Choose a plan below to get started."
   - ✅ Three plan cards displayed (Starter, Professional, Enterprise)
   - ✅ Each plan shows:
     - Plan name
     - Price per month
     - Description (if any)
     - "Subscribe Now" button

### Test 5.2: Subscribe to Plan

1. **On billing page**, click "Subscribe Now" for "Starter" plan

**Expected Result:**
   - ✅ No error (in development mode)
   - ✅ Page may reload or show success message
   - ✅ Subscription created in database

### Test 5.3: Verify Subscription in Admin

1. **Navigate to:** `http://127.0.0.1:8000/admin/`
2. **Click:** "Subscriptions" in Core section

**Expected Result:**
   - ✅ New subscription appears in list
   - ✅ Shows: `Acme Corp - Starter`
   - ✅ Status shows: `incomplete` or `active`

### Test 5.4: Cancel Subscription

1. **Login** as `testuser`
2. **Navigate to:** `http://127.0.0.1:8000/billing/`

**Expected Result:**
   - ✅ Shows "Active Subscription"
   - ✅ Displays plan name and renewal date
   - ✅ "Cancel Subscription" button is visible

3. **Click:** "Cancel Subscription"

**Expected Result:**
   - ✅ Subscription canceled
   - ✅ Status updated to "canceled"
   - ✅ Back to "No active subscription" message

---

## Phase 6: User Management Testing

### Test 6.1: Create Admin User

1. **Login** as superuser (`admin`)
2. **Navigate to:** `http://127.0.0.1:8000/admin/`
3. **Click:** "Users" > "ADD USER"
4. **Fill in:**
   - Username: `adminuser`
   - Password: `AdminPass123!`
   - Confirm password: `AdminPass123!`
5. **Scroll down and set:**
   - Tenant: `Acme Corp`
   - Role: `admin`
   - Staff status: ✅ (check it)
   - Superuser status: ✅ (check it)
6. **Click:** "SAVE"

### Test 6.2: Access User Management Page

1. **Login** as `adminuser`
2. **Navbar should show:** "User Management" link
3. **Click:** "User Management"
4. **Navigate to:** `http://127.0.0.1:8000/users/`

**Expected Result:**
   - ✅ Page loads successfully
   - ✅ Shows user list with columns:
     - Username
     - Email
     - First Name
     - Role
     - Tenant
   - ✅ "+ Add New User" button visible

### Test 6.3: Create New User via UI

1. **On User Management page**, click "+ Add New User"
2. **Fill in form:**
   - Username: `newuser`
   - Email: `newuser@example.com`
   - First Name: `New`
   - Last Name: `User`
   - Role: `user`
   - Password: `NewPass123!`
   - Confirm Password: `NewPass123!`
3. **Click:** "Create User"

**Expected Result:**
   - ✅ User created successfully
   - ✅ Redirected to user list
   - ✅ New user appears in list with correct tenant

### Test 6.4: Verify User List Filtering

1. **On user list page**

**Expected Result:**
   - ✅ Shows only users in "Acme Corp" tenant
   - ✅ Does NOT show users from other tenants
   - ✅ Contains:
     - `adminuser` (admin role)
     - `testuser` (user role)
     - `newuser` (user role)

---

## Phase 7: Admin Dashboard Testing

### Test 7.1: Access Admin Dashboard

1. **Login** as `adminuser`
2. **Navbar should show:** "Admin Dashboard" link
3. **Click:** "Admin Dashboard"
4. **Navigate to:** `http://127.0.0.1:8000/admin-dashboard/`

**Expected Result:**
   - ✅ Page loads successfully
   - ✅ Shows 3 dashboard cards:
     - Users - Link to "Manage Users"
     - Projects - Link to "View Projects"
     - System - Link to "Django Admin"
   - ✅ Shows system status section with:
     - User: `adminuser`
     - Role: `Admin`
     - Tenant: `Acme Corp`
     - Superuser: `Yes`

### Test 7.2: Navigate to Django Admin

1. **On Admin Dashboard**, click "Django Admin" card
2. **Navigate to:** `http://127.0.0.1:8000/admin/`

**Expected Result:**
   - ✅ Django admin loads successfully
   - ✅ Can see all models:
     - Plans
     - Subscriptions
     - Tenants
     - Projects
     - Users
     - Groups
     - Permissions

---

## Phase 8: Role-Based Access Control Testing

### Test 8.1: Test Regular User Permissions

1. **Login** as `testuser` (regular user, not admin)
2. **Check navbar:**

**Expected Result:**
   - ✅ See: Home, Projects, Billing
   - ❌ DO NOT see: User Management, Admin Dashboard

3. **Try direct URL:** `http://127.0.0.1:8000/users/`

**Expected Result:**
   - ✅ Redirected or shown error (access denied)

### Test 8.2: Test Admin User Permissions

1. **Login** as `adminuser` (admin role)
2. **Check navbar:**

**Expected Result:**
   - ✅ See: Home, Projects, Billing
   - ✅ See: User Management, Admin Dashboard

3. **Access:** All admin pages

**Expected Result:**
   - ✅ All admin pages accessible

---

## Phase 9: Multi-Tenant Testing

### Test 9.1: Create Second Tenant

```bash
python manage.py setup_tenant --tenant-name "Globex Corp" --domain "globex.local"
```

### Test 9.2: Create User for Second Tenant

1. **Go to admin:** `http://127.0.0.1:8000/admin/`
2. **Users** > **ADD USER**
3. **Create:**
   - Username: `globexadmin`
   - Tenant: `Globex Corp`
   - Role: `admin`
4. **Save**

### Test 9.3: Verify Tenant Isolation

1. **Login** as `adminuser` (Acme Corp)
2. **Go to:** User Management (`/users/`)

**Expected Result:**
   - ✅ See only Acme Corp users:
     - adminuser
     - testuser
     - newuser
   - ❌ DO NOT see: globexadmin

3. **Login** as `globexadmin` (Globex Corp)
4. **Go to:** User Management (`/users/`)

**Expected Result:**
   - ✅ See only Globex Corp users
   - ❌ DO NOT see: Acme Corp users

---

## Phase 10: Navigation & Styling Testing

### Test 10.1: Check Navbar Styling

1. **Navigate to home:** `http://127.0.0.1:8000/`

**Expected Result:**
   - ✅ Professional navbar with dark background
   - ✅ Links properly spaced
   - ✅ Responsive layout

### Test 10.2: Check Page Styling

1. **Visit various pages:**
   - `/projects/`
   - `/billing/`
   - `/users/`
   - `/admin-dashboard/`

**Expected Result:**
   - ✅ All pages have consistent styling
   - ✅ Tables are formatted nicely
   - ✅ Forms are user-friendly
   - ✅ Buttons are styled and functional

---

## Phase 11: Error Handling Testing

### Test 11.1: Access Without Authentication

1. **Logout** (if logged in)
2. **Try to access:** `http://127.0.0.1:8000/billing/`

**Expected Result:**
   - ✅ Redirected to login page

### Test 11.2: Access Without Tenant

1. **Create new user** WITHOUT assigning tenant:
   ```bash
   python manage.py createsuperuser
   # Username: notenant
   ```

2. **Login** as this user
3. **Try to access:** `http://127.0.0.1:8000/projects/`

**Expected Result:**
   - ✅ Shows friendly error message

### Test 11.3: Test Invalid Credentials

1. **Go to:** `http://127.0.0.1:8000/login/`
2. **Enter:**
   - Username: `invaliduser`
   - Password: `wrongpass`
3. **Click:** Login

**Expected Result:**
   - ✅ Error message appears: "Invalid username or password"

---

## Phase 12: Final Verification Checklist

| Feature | Status | Notes |
|---------|--------|-------|
| User Registration | ✅ | Users can create accounts |
| User Login/Logout | ✅ | Authentication working |
| Tenant Assignment | ✅ | Users linked to tenants |
| Project Management | ✅ | Projects visible by tenant |
| Billing Page | ✅ | Plans displayed correctly |
| Subscribe to Plan | ✅ | Subscriptions created |
| User Management | ✅ | Admin can create users |
| Admin Dashboard | ✅ | Admin overview page works |
| Multi-Tenancy | ✅ | Data isolated by tenant |
| Role-Based Access | ✅ | Permissions enforced |
| Error Handling | ✅ | Friendly error messages |
| Styling/UI | ✅ | Professional appearance |
| Navigation | ✅ | Menus updated by role |

---

## Common Test Scenarios

### Scenario A: Complete User Journey

1. Register as new user
2. Admin assigns tenant
3. User views projects
4. User views billing plans
5. User subscribes to plan
6. Admin cancels subscription

### Scenario B: Multi-Tenant Verification

1. Create 2+ tenants
2. Create admin for each tenant
3. Verify each admin sees only their tenant's data
4. Verify users can't access other tenant's data

### Scenario C: Permission Testing

1. Create regular user (no admin)
2. Verify can't access admin features
3. Promote to admin
4. Verify admin features now accessible
5. Demote back to user
6. Verify access revoked

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Can't access `/billing/` | Assign user to a tenant in admin |
| User not showing in list | Check if user is in same tenant |
| Plan not appearing | Run `create_plans` management command |
| Login not working | Check database migrations with `migrate` |
| 404 on custom pages | Verify URLs in `saas_project/urls.py` |

---

## Next Steps After Testing

1. ✅ Confirm all features work
2. ✅ Note any issues found
3. ✅ Get Stripe API keys from stripe.com
4. ✅ Update `.env` with real keys
5. ✅ Enable real payment processing
6. ✅ Deploy to production

---

**Last Updated:** May 10, 2026
**SaaS Version:** 1.0
