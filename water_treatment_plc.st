PROGRAM main
  VAR
    Tank_Level AT %MD0 : REAL;
    Pump_Running AT %QX0.0 : BOOL;
    Valve_Open AT %QX0.1 : BOOL;
    Unauthorized_Access AT %MX0.0 : BOOL;
    System_Alarm AT %QX0.3 : BOOL;
  END_VAR

  (* Water Treatment PLC Simulation *)

  Tank_Level := 75.0;

  IF Unauthorized_Access THEN
      Valve_Open := FALSE;
      Pump_Running := FALSE;
      System_Alarm := TRUE;
  ELSE
      Valve_Open := TRUE;
      Pump_Running := TRUE;
      System_Alarm := FALSE;
  END_IF;
END_PROGRAM


CONFIGURATION Config0

  RESOURCE Res0 ON PLC
    TASK task0(INTERVAL := T#100ms,PRIORITY := 1);
    PROGRAM instance0 WITH task0 : main;
  END_RESOURCE
END_CONFIGURATION
