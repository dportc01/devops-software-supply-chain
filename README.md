# Task 1: Dependency Analysis and SCA

## Identify direct and transitive dependencies.

Analizing the file `trivity-reports.json` generated on **13/12/2026** using:

```
trivy image --format json --output trivy-report.json ros:lyrical-ros-base
```

Three different types of dependecies or package types can be identified inside the **Resutls** section: **ubuntu**, **python-pkg** and **gobinary**.

Inside the ubuntu section it is not specified what packages constiture as direct and indirect but we can determine what packages are indirect to a specific package if they are liste on the **DependsOn** field.

On the **python-pkg** section there is no field or indicator that helps determine if the packages is direct or indirect.

On the **gobinary** section the direct package `stdlib@v1.27.3` can be distinguished thanks to the field **Relationship**, and it is also safe to assume that the packages listed bellow `github.com/canonical/pebble@v1.33.3-0.20261021134118-f036f355de35` are direct, as the **Relationship** of this package is of **root**
