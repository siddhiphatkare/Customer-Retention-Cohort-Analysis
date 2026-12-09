USE master;
GO
IF DB_ID(N'CustomerRetentionCohorts') IS NULL
    CREATE DATABASE CustomerRetentionCohorts;
GO
