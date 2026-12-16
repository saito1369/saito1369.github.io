;;; export_all.el --- Batch export content-org/*.org with ox-hugo -*- lexical-binding: t; -*-
;; Usage:
;;   emacs --batch -Q -l scripts/export_all.el

(let* ((root (expand-file-name
              ".."
              (file-name-directory (or load-file-name buffer-file-name))))
       (deps-dir (expand-file-name ".ox-hugo-deps" root))
       (org-dir (expand-file-name "content-org" root)))
  (when (file-directory-p deps-dir)
    (add-to-list 'load-path (expand-file-name "tomelr" deps-dir))
    (add-to-list 'load-path (expand-file-name "ox-hugo" deps-dir)))
  (require 'org)
  (require 'ox-hugo)

  ;; Avoid executing org-babel code blocks during export
  (setq org-export-use-babel nil)
  ;; Avoid prompt or backup files in batch mode
  (setq make-backup-files nil)
  (setq auto-save-default nil)

  (let ((files (directory-files org-dir t "\\.org\\'"))
        (count 0)
        (errors 0))
    (dolist (f files)
      (unless (string= (file-name-nondirectory f) "setupfile.org")
        (message "Exporting %s ..." (file-name-nondirectory f))
        (condition-case err
            (with-current-buffer (find-file-noselect f)
              (let ((out (org-hugo-export-to-md)))
                (message "  -> %s" out)
                (setq count (1+ count)))
              (kill-buffer))
          (error
           (message "ERROR exporting %s: %S" (file-name-nondirectory f) err)
           (setq errors (1+ errors))))))
    (message "\nExport finished: %d succeeded, %d failed." count errors)
    (when (> errors 0)
      (kill-emacs 1))))
