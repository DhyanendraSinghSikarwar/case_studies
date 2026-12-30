Attribute VB_Name = "RefreshAndSave"
Option Explicit

' Refreshes every query and pivot, then saves the Report sheet as a dated PDF next to the workbook.
' How to add it: press Alt+F11, then File > Import File and choose this file.
' Save the workbook as .xlsm. Run it from Developer > Macros.
' Not run in Excel yet: try it once and check the PDF.
Sub RefreshAndSavePdf()
    Dim pdfPath As String

    If ThisWorkbook.Path = "" Then
        MsgBox "Save the workbook first, so that the PDF has a folder to go to."
        Exit Sub
    End If

    ThisWorkbook.RefreshAll
    Application.CalculateUntilAsyncQueriesDone      ' wait until every query has finished
    Application.Calculate

    pdfPath = ThisWorkbook.Path & Application.PathSeparator & _
              "Unbilled homes " & Format(ThisWorkbook.Worksheets("Report").Range("C5").Value, "yyyy-mm") & ".pdf"

    ThisWorkbook.Worksheets("Report").ExportAsFixedFormat Type:=xlTypePDF, Filename:=pdfPath, OpenAfterPublish:=False
    MsgBox "Saved: " & pdfPath
End Sub
