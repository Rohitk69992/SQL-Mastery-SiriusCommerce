-- Deployment diagnostics for SSMS
SELECT @@SERVICENAME AS InstanceName, DB_NAME() AS DatabaseName,
       DATABASEPROPERTYEX(DB_NAME(), 'Updateability') AS AccessMode,
       CONNECTIONPROPERTY('net_transport') AS Transport;
