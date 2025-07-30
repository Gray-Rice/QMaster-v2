#!/bin/bash

curl -s -o /dev/null -w "%{http_code}" "http://localhost:5000/reminders/daily" -H "User-Agent: Cron-Health-Check"