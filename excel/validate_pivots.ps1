$ErrorActionPreference = 'Stop'
$source = Join-Path $PSScriptRoot 'Retention_Validation.xlsx'
$target = Join-Path $PSScriptRoot 'Retention_Validated_Pivots.xlsx'
$excel = New-Object -ComObject Excel.Application
$excel.DisplayAlerts = $false
$book = $null

function Add-Pivot($sourceName, $name, $row, $measures) {
    $sheet = $book.Worksheets.Item($sourceName)
    $sourceRange = "'" + $sourceName + "'!" + $sheet.UsedRange.Address($true, $true, -4150)
    $cache = $book.PivotCaches().Create(1, $sourceRange)
    $output = $book.Worksheets.Add()
    $output.Name = $name
    $pivot = $cache.CreatePivotTable($output.Range('A3'), $name)
    $pivot.PivotFields($row).Orientation = 1
    foreach ($field in $measures) {
        $null = $pivot.AddDataField($pivot.PivotFields($field[0]), $field[1], $field[2])
    }
    return $pivot
}

try {
    $book = $excel.Workbooks.Open($source)
    $customers = Add-Pivot 'Customers' 'CustomerCheck' 'segment' @(
        @('customer_id', 'Customer records', -4112),
        @('frequency', 'Eligible orders', -4157),
        @('revenue_gbp', 'Gross eligible GBP', -4157)
    )
    $monthly = Add-Pivot 'Monthly' 'MonthlyCheck' 'partial' @(
        @('new_customers', 'First observed customers', -4157),
        @('orders', 'Monthly orders', -4157)
    )
    $cohorts = Add-Pivot 'Cohorts' 'CohortCheck' 'cohort' @(
        @('active', 'Month zero customers', -4157),
        @('retention', 'Month zero retention', -4106)
    )
    $age = $cohorts.PivotFields('age')
    $age.Orientation = 3
    $age.CurrentPage = '0'
    $customerCount = $customers.GetPivotData('Customer records').Value2
    $orderCount = $customers.GetPivotData('Eligible orders').Value2
    $spend = $customers.GetPivotData('Gross eligible GBP').Value2
    if ($monthly.GetPivotData('First observed customers').Value2 -ne $customerCount -or
        $monthly.GetPivotData('Monthly orders').Value2 -ne $orderCount -or
        $cohorts.GetPivotData('Month zero customers').Value2 -ne $customerCount -or
        $cohorts.GetPivotData('Month zero retention').Value2 -ne 1) {
        throw 'Excel PivotTable checks failed'
    }
    $book.SaveAs($target, 51)
    Write-Output "Excel PivotTables matched: $customerCount customers, $orderCount orders, $spend GBP, month zero = 100%"
} finally {
    if ($book) { $book.Close($false) }
    $excel.Quit()
}
