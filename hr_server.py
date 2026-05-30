# hr_server.py
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("hr-server")

EMPLOYEES = {
 "E001": {"name": "Mohamed Alami", "dept": "IT", "salary": 18000, "title": "Senior Dev"},
 "E002": {"name": "Fatima Zahra", "dept": "IT", "salary": 15000, "title": "Data Engineer"},
 "E003": {"name": "Karim Bennani", "dept": "Sales", "salary": 14000, "title": "Account Manager"},
 "E004": {"name": "Sara El Fassi", "dept": "HR", "salary": 16000, "title": "HR Lead"},
 "E005": {"name": "Youssef Tazi", "dept": "IT", "salary": 22000, "title": "Tech Lead"},
}

@mcp.tool()
def get_employee(employee_id: str) -> dict:
    """Retrieve an employee's full record by ID."""
    if employee_id not in EMPLOYEES:
        return {"error": f"No employee with ID {employee_id}"}
    return {"id": employee_id, **EMPLOYEES[employee_id]}

@mcp.tool()
def list_employees_by_department(department: str) -> list[dict]:
    """List all employees belonging to a given department."""
    dept = department.strip().lower()
    return [
        {"id": eid, **info}
        for eid, info in EMPLOYEES.items()
        if info["dept"].lower() == dept
    ]

@mcp.tool()
def update_salary(employee_id: str, new_salary: float) -> dict:
    """Update the salary of an employee."""
    if employee_id not in EMPLOYEES:
        return {"error": f"No employee with ID {employee_id}"}
    if not 10_000 <= new_salary <= 50_000:
        return {"error": "Salary must be between 10 000 and 50 000 MAD"}
    
    old = EMPLOYEES[employee_id]["salary"]
    EMPLOYEES[employee_id]["salary"] = new_salary
    return {
        "ok": True,
        "id": employee_id,
        "old_salary": old,
        "new_salary": new_salary,
    }

if __name__ == "__main__":
    mcp.run(transport="stdio")