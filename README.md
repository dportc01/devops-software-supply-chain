# Task 1: Dependency Analysis and SCA

## Identify direct and transitive dependencies.

Three different types of dependecies or package types can be identified inside the **Resutls** section: **ubuntu**, **python-pkg** and **gobinary**.

Inside the **ubuntu** section, it is not specified what packages constiture as direct and indirect but we can determine what packages are indirect to a specific package if they are liste on the **DependsOn** field.

On the **python-pkg** section, there is no field or indicator that helps determine if the packages is direct or indirect.

On the **gobinary** section, the direct package `stdlib@v1.27.3` can be distinguished thanks to the field **Relationship**, and it is also safe to assume that the packages listed bellow `github.com/canonical/pebble@v1.33.3-0.20261021134118-f036f355de35` are direct, as the **Relationship** of this package is of **root**.

## Scan the selected repository or container image.

The scan result of **ros:lyrical-ros-base** performed by trivity is inside `trivity-reports.json`, generated on **13/12/2026** using:

```Shell
trivy image --format json --output trivy-report.json ros:lyrical-ros-base
```

## Classify findings by severity and affected version.

To obtain a detailed classification fo the vulnerabilities I used the python script `vulnerability_counter.py`

On the **ubuntu** section 3289 vulnerabilities where found:

- CRITICAL: 42 found
- HIGH: 585 found
- LOW: 1258 found
- MEDIUM: 1404 found

On the **python-pkg** section no vulnerabilities where found.

Finally on the **gobinary** section 7 vulnerabilities where found:

- MEDIUM: 1 found
- UNKNOWN: 6 found

The affected version can be found the field **InstalledVersion**.

## Assess reachability, exposure and operational impact.

Most of the vulnerabilities are found at an os level, so the reachibility were one of these be exploited is probably high, when performing a serach using VSCode when can find 57 results under the "/S:C/" string query, meaing the scope some vulnerabilities is changed, being it possible to affect other components past the originaly affected componentes, using parameters from CVSS v4 "/SC:H/SI:H/" the same vulnerability was found across 7 different instances. Also the relation of vulnerabilities (3296) to dependencies (690) seems to sugest that most of the depdendencies are compromised or that vulnerability is realy comon on our enviroment leading to high reachability.

The ammount of vulnerabilities suggest a high exposure, queries for the attack vector "/AV:N/" yield an ammount of 652 coincidences altough this ammount is unnacurate due to both CVSS v4 and v3 including it and due to same reports from different vendors, still this guarantes that some of the vulnerabilities risk network esposure.

Operational impact depends greatly on the context of the application, regardless 42 critical vulnerabilities at OS level may lead to notable operational impact.

## Propose remediation or documented exceptions.

The most straightforwards remediation would be to update dependencies with a **Status** of "fixed" to the version listed on the **FixedVersion** field, on the cases where updating proves to be imposible due to the **Status** being "affected" or because the updated version is incompatible an execption could be made depending on the case or external security messaures could be implemented.

# Task 2: Generate an SBOM

## Generate a machine-readable CycloneDX or SPDX inventory.

For this part I made an image `src/Dockerfile`, tagged as **matrix-multiplication** and generated its SBOM trough:

```Shell
syft matrix-multiplication -o cyclonedx-json > sbom.json
```

Results on `sbom.json`.

## Identify names, versions, licenses and dependency relationships where available.

Names can be identified on `sbom.json` on the **name** filed, in an similar way the rest can be indentified on the fields with similar names: **version**, **licenses** and **dependencies** or **dependsOn**

## Compare source and container inventories.

To compare to the source, I generated it's SBOM.

```Shell
syft dir:./src/ -o cyclonedx-json > source-sbom.json
```

Results on `source-sbom.json`.

Afterwards I generated a .tsv file containen the components name and version of both.

```Shell
jq -r '.components[]? | [.name,.version] | @tsv' source-sbom.json | sort -u > source.tsv
jq -r '.components[]? | [.name,.version] | @tsv' sbom.json | sort -u > image.tsv
```

`source.tvs` corresponds with the source and `image.tsv` corresponds with the container. Finally I calculated the difference using the **diff** utility, the result can be viewed on `diff.txt`.
