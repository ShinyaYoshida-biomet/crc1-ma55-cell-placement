# Compute the published k-medoids and silhouette check on tree path lengths.
# Usage: Rscript check_sifit.R distances.tsv inputs/CRC1.SiFit.input inputs/CRC1_cell.labels
suppressMessages(library(cluster))
args <- commandArgs(trailingOnly = TRUE)
d <- as.matrix(read.delim(args[1], row.names = 1, check.names = FALSE))
calls <- as.matrix(read.table(args[2])[, -1])
cells <- scan(args[3], what = character(), quiet = TRUE)
stopifnot(identical(rownames(d), cells), identical(colnames(d), cells))
mutated <- colSums(calls == 1) > 0
distances <- as.dist(d[mutated, mutated])
rows <- lapply(2:5, function(k) {
    fit <- pam(distances, k, diss = TRUE)
    cl <- fit$clustering
    data.frame(k = k, mean_silhouette = fit$silinfo$avg.width,
               with_PA62 = unname(cl["MA_55"] == cl["PA_62"]),
               with_MA54 = unname(cl["MA_55"] == cl["MA_54"]),
               PA87_with_PA75 = unname(cl["PA_87"] == cl["PA_75"]))
})
values <- do.call(rbind, rows)
values$selected <- seq_len(nrow(values)) == which.max(values$mean_silhouette)
write.table(values, stdout(), sep = "\t", row.names = FALSE, quote = FALSE)
