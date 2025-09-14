Sub FormatSheet()

    Dim ws As Worksheet
    Set ws = ActiveSheet

    ' Format the header row (assuming headers are in row 1)
    With ws.Rows(1)
        .Font.Bold = True
        .Font.Size = 12
        .Interior.Color = RGB(200, 200, 200) ' Light gray background
        .HorizontalAlignment = xlCenter
    End With

    ' Auto-fit columns
    ws.Columns.AutoFit

    ' Add a simple border around the used range
    ws.UsedRange.Borders.LineStyle = xlContinuous
    ws.UsedRange.Borders.Weight = xlThin

    ' Optional: Freeze the header row
    ws.Rows("2:2").Select
    ActiveWindow.FreezePanes = True

    ' Go back to the top
    ws.Range("A1").Select

End Sub