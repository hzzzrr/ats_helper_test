# Create a scheduled task to run the scheduler.py on login
$ActionPath = "powershell.exe"
$ActionArguments = "-ExecutionPolicy Bypass -WindowStyle Hidden -File `"$PSScriptRoot\run_scheduler.ps1`""
$TaskName = "AI Research Email Scheduler"
$Description = "Runs the AI Research Email Scheduler every hour"

# Create the scheduled task action
$Action = New-ScheduledTaskAction -Execute $ActionPath -Argument $ActionArguments

# Create the trigger - at user logon
$Trigger = New-ScheduledTaskTrigger -AtLogon

# Register the task
Register-ScheduledTask -TaskName $TaskName -Action $Action -Trigger $Trigger -Description $Description

Write-Host "Scheduled task '$TaskName' created. The email scheduler will start automatically at logon."