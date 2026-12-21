-- Q1: Which devices require repair, and who/where are they assigned to?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair'
ORDER BY device_id;

-- Q2: How many devices are in each operational status?
SELECT status, COUNT(*) AS device_count
FROM devices
GROUP BY status
ORDER BY status;

-- Q3: Which spare devices are available, and where are they located?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Spare'
ORDER BY device_id;
