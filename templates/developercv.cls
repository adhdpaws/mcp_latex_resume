%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Developer CV
% LaTeX Class
% Version 2.0 (12/10/23)
%
% This class originates from:
% http://www.LaTeXTemplates.com
%
% Authors:
% Omar Roldan
% Based on a template by  Jan Vorisek (jan@vorisek.me)
% Based on a template by Jan Küster (info@jankuester.com)
% Modified for LaTeX Templates by Vel (vel@LaTeXTemplates.com)
%
% License:
% The MIT License (see included LICENSE file)
%
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

%----------------------------------------------------------------------------------------
%	CLASS CONFIGURATION
%----------------------------------------------------------------------------------------

\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{developercv}[2023/10/12 Developer CV class v2.0]

\DeclareOption*{\PassOptionsToClass{\CurrentOption}{extarticle}} % Pass through any options to the base class
\ProcessOptions\relax % Process given options

\LoadClass{extarticle} % Load the base class

%----------------------------------------------------------------------------------------
%	PACKAGES AND OTHER DOCUMENT CONFIGURATIONS
%----------------------------------------------------------------------------------------

\setlength{\parindent}{0mm} % Suppress paragraph indentation

\usepackage[hidelinks]{hyperref} % Required for links but hide the default boxes around links

\pagestyle{empty} % No headers or footers

\usepackage{moresize} % Provides more font size commands (\HUGE and \ssmall)
\usepackage{enumitem}
%----------------------------------------------------------------------------------------
%	PAGE LAYOUT
%----------------------------------------------------------------------------------------

\usepackage{geometry} % Required for adjusting page dimensions and margins

\geometry{
	paper=a4paper, % Paper size, change to letterpaper for US letter size
	top=1.6cm, % Top margin
	bottom=1.6cm, % Bottom margin
	left=1.6cm, % Left margin
	right=1.6cm, % Right margin
	headheight=0.75cm, % Header height
	footskip=1cm, % Space from the bottom margin to the baseline of the footer
	headsep=0.5cm, % Space from the top margin to the baseline of the header
	%showframe, % Uncomment to show how the type block is set on the page
}

%----------------------------------------------------------------------------------------
%	FONTS
%----------------------------------------------------------------------------------------

\usepackage[utf8]{inputenc} % Required for inputting international characters
\usepackage[T1]{fontenc} % Output font encoding for international characters

\usepackage[default]{raleway}
%\usepackage[defaultsans]{droidsans}
%\usepackage{cmbright}

\renewcommand*\familydefault{\sfdefault} % Force the sans-serif version of any font used

%------------------------------------------------

\usepackage{fontawesome} % Required for FontAwesome icons

% Command to output an icon in a black square box with text to the right
\newcommand{\icon}[3]{% The first parameter is the FontAwesome icon name, the second is the box size and the third is the text
	\vcenteredhbox{\colorbox{white}{\makebox(#2, #2){\textcolor{black}{\Large\csname fa#1\endcsname}}}}% Icon and box
	\hspace{0.1cm}% Whitespace
	\vcenteredhbox{\textcolor{black}{#3}}% Text
}

%----------------------------------------------------------------------------------------
%	GRAPHICS DEFINITIONS
%---------------------------------------------------------------------------------------- 

\usepackage{tikz} % Required for creating the plots
\usetikzlibrary{shapes, backgrounds}
\tikzset{x=1cm, y=1cm} % Default tikz units

% Command to vertically centre adjacent content
\newcommand{\vcenteredhbox}[1]{% The only parameter is for the content to centre
	\begingroup%
		\setbox0=\hbox{#1}\parbox{\wd0}{\box0}%
	\endgroup%
}

%----------------------------------------------------------------------------------------
%	CUSTOM SECTIONS
%----------------------------------------------------------------------------------------
\def\Vhrulefill{\leavevmode\leaders\hrule height 0.7ex depth \dimexpr0.4pt-0.7ex\hfill\kern0pt}

% Command to output section title headings
\newcommand{\cvsect}[1]{% The only parameter is the section text
	\vspace{\baselineskip} % Whitespace before the section title
	\textcolor{black}{ \MakeUppercase{\textbf{#1}}} \hspace{4pt} \Vhrulefill \\
     % Section title
    
}

%----------------------------------------------------------------------------------------
%	ENTRY LIST
%----------------------------------------------------------------------------------------

\usepackage{longtable} % Required for tables that span multiple pages
\setlength{\LTpre}{0pt} % Remove default whitespace before longtable
\setlength{\LTpost}{0pt} % Remove default whitespace after longtable

\setlength{\tabcolsep}{0pt} % No spacing between table columns

% Environment to hold a new list of entries
\newenvironment{entrylist}{
	\begin{longtable}[H]{l l}
}{
	\end{longtable}
}

\newcommand{\entry}[4]{% First argument for the leftmost date(s) text, second is for the bold entry heading, third is for the bold right-aligned entry qualifier and the fourth is for the entry description
	\parbox[t]{0.15\textwidth}{% 17.5% of the text width of the page
	   \small #1 % Leftmost entry date(s) text
	}%
	&\parbox[t]{0.85\textwidth}{% 82.5% of the text width of the page
		\textbf{#2}% Entry heading text
		\hfill% Horizontal whitespace
		{\footnotesize \textbf{\textcolor{black}{#3}}}\\% Right-aligned entry qualifier text
	\begin{minipage}{0.85\textwidth} % Ensures it fits within the column
		    \vspace{6pt} % Adds vertical space between heading and description
		    #4 % Entry description text
		\end{minipage}
	}\\\\}

\newcommand{\shortentry}[2]{% First argument: left-aligned section, Second argument: stacked heading-right aligned pairs
	\parbox[t]{0.15\textwidth}{% 15% of the text width
	   \small #1 % Leftmost entry text (this will be used for the first row)
	}%
	&\parbox[t]{0.85\textwidth}{% 85% of the text width
		\renewcommand{\arraystretch}{1.2} % Adjust row spacing
		\begin{tabular}{p{0.8\textwidth} p{0.2\textwidth}} % Ensure proper two-column layout
			#2 % Second argument containing the content for each row
		\end{tabular}
	}\\\\
}

\newcommand{\skillsentry}[2]{% First argument: left-aligned section, Second argument: skills content
	\parbox[t]{0.15\textwidth}{% 25% of the text width - top aligned
	   \small \raggedright #1 % Leftmost entry text, top-aligned and left-justified
	}%
	&\parbox[t]{0.85\textwidth}{% 75% of the text width - top aligned
		#2 % Second argument containing the skills content
	}\\[4pt]
}

% Command for full-width entries like Professional Summary with increased line spacing
\newcommand{\summaryentry}[1]{% Single argument for full-width content
	\multicolumn{2}{p{1\textwidth}}{% Span both columns and use full width
		\renewcommand{\baselinestretch}{1.2}% Increase line spacing
		\selectfont% Apply the line spacing
		#1 % Entry content with left alignment
		\renewcommand{\baselinestretch}{1.2}% Reset to default
		\selectfont% Apply the reset
	}\\\\
}

% Command for experience entries with top-to-bottom layout and bullet points
\newcommand{\experienceentry}[4]{% #1: Company Name, #2: Designation, #3: Date range, #4: Bullet points
	\multicolumn{2}{p{1\textwidth}}{% Span both columns and use full width
		\begin{minipage}{\textwidth}
			% Company name and date range on the same line
			\textbf{\large{#1}} \hfill {\small \textbf{\textcolor{black}{#3}}} \\[2pt]
			% Designation below company name
			\normalsize{\textit{#2}} \\[4pt]
			\vspace{-\baselineskip}
			% Bullet points content with itemize environment
			\begin{itemize}[leftmargin=*, itemsep=2pt, parsep=0pt, topsep=2pt]
				#4
			\end{itemize}
		\end{minipage}
	}\\\\[3pt]
}

% Command for project entries with custom layout and bullet points
\newcommand{\projectentry}[4]{% #1: Title, #2: Technologies, #3: Link, #4: Description items
	\multicolumn{2}{p{1\textwidth}}{% Span both columns and use full width
		\begin{minipage}{\textwidth}
			% Title, technologies, and link on the same line
			{\normalsize \textbf{#1}} | {\textit{#2}} \hfill {\small \textbf{\textcolor{black}{{#3}}}} \\[4pt]
			\vspace{-\baselineskip}
			% Description with bullet points
			\begin{itemize}[leftmargin=*, itemsep=3pt, parsep=0pt, topsep=2pt]
				#4
			\end{itemize}
		\end{minipage}
	}\\\\[3pt]
}

% Command for education entries with custom layout
\newcommand{\educationentry}[5]{% #1: College, #2: Years, #3: Study, #4: Location, #5: CGPA
	\multicolumn{2}{p{1\textwidth}}{% Span both columns and use full width
		\begin{minipage}{\textwidth}
			% College name and years on the same line
			\textbf{#1} \hfill {\small \textbf{\textcolor{black}{#2}}} \\[2pt]
			% Study, CGPA, and location on the second line
			\textit{#3} | \textit{CGPA #5} \hfill {\small \textcolor{black}{#4}}
		\end{minipage}
	}\\\\
}

% Command for certification entries with clean layout
\newcommand{\certificationentry}[2]{% #1: Certification Name, #2: Verify Link
	\multicolumn{2}{p{1\textwidth}}{% Span both columns and use full width
		\begin{minipage}{\textwidth}
			% Certification name and verify link on the same line
			#1 \hfill {\footnotesize \textbf{\textcolor{black}{#2}}}
		\end{minipage}
	}\\[3pt]
}

% Command for achievements entries with bullet points
\newcommand{\achievementsentry}[1]{% #1: Achievement bullet points
	\multicolumn{2}{p{1\textwidth}}{% Span both columns and use full width
		\begin{minipage}{\textwidth}
			% Achievement bullet points
			\begin{itemize}[leftmargin=*, itemsep=4pt, parsep=0pt, topsep=6pt]
				#1
			\end{itemize}
		\end{minipage}
	}\\[3pt]
}

% Command to output a separator slash between lists, e.g. '  /  '
\newcommand{\slashsep}{\hspace{3mm}/\hspace{3mm}}